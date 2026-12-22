# overview

在某一些场景中，`refcount_get`的操作需要用自旋锁保护。例如`dentry` 的`refcount get` 需要和dentry的释放流程互斥，所以在这种场景下，`refcount`的操作往往是这样:
```
spin_lock()
refcount++
spin_unlock()
```

但是，在大部分的时间里，往往都是需要做`refcount get`, 例如 `do_lookup()`。这样多个refcount get 线程不需要加自旋锁保护。

> [!question] 在这样的场景下，能否绕过 spinlock 直接操作refcount?

> [!success] `lockref` 就是为了达成这一目的: **可以用==一次 原子操作==(`cmpxchg`) 来==同时==检查锁状态/引用计数，并尝试更新引用计数**

## 设计理念

* 将refcount和 spinlock放到一个数据结构中，这个数据结构的总大小是`8-byte`, 可以通过一次原子操作操作。
* `lockref` 主要优化，其他互斥流程未主动加自旋锁的情况下，多个CPU同时调用`refcount_get()` 的流程
	* 回退到原始操作的情况
		* 在操作初发现已经cpu主动加自旋锁
		* 尝试多次(100) `cmpxchg`操作失败
	* 使用优化流程概述:
		* 做一个循环，这个循环判断条件是，是否已经cpu主动加自旋锁
		* 获取old，将{ `++old.count, lock_count=0`)  通过`cmpxchg64`交换。
		* 交换失败继续循环

> [!faq] 为什么这个能优化性能
> 省掉了一次自旋锁操作。

> [!todo] 优化性能的细节？ TODO

# 数据结构
```cpp
struct lockref {
	union {
#if USE_CMPXCHG_LOCKREF
		aligned_u64 lock_count;
#endif
		struct {
			spinlock_t lock;
			int count;
		};
	};
};
```

# API

## API overview

| API name     | 作用                         | details                           |
| ------------ | -------------------------- | --------------------------------- |
| lockref_init | 初始化`lockref`               | -                                 |
| lockref_get  | 使用`lockref`的优化机制自增refcount | 满足条件情况下使用`lockref`机制<br>否则回退到原始机制 |

## lockref_init
```cpp
static inline void lockref_init(struct lockref *lockref)
{
	spin_lock_init(&lockref->lock);
	lockref->count = 1;
}
```

# lockref_get
```cpp
void lockref_get(struct lockref *lockref)
{
	//这里是一个宏，在配置了 USE_CMPXCHG_LOCKREF
	//的情况下，使用 cmpxchg 操作 同时完成获取锁和更新
	//引用计数
	CMPXCHG_LOOP(
		new.count++;
	,
		return;
	);
	
	/*
	 * 这里是不配置 USE_CMPCHG_LOCKREF 的情况下的回退方案
	 * 即回退到原始方案:
	 * - 获取自旋锁
	 * - 更新refcount
	 * - 释放自旋锁
	 */
	spin_lock(&lockref->lock);
	lockref->count++;
	spin_unlock(&lockref->lock);
}
```

展开 `CMPXCHG_LOOP`
```cpp
#define CMPXCHG_LOOP(CODE, SUCCESS) do {					\
	//仅尝试100次
	int retry = 100;							\
	struct lockref old;							\
	BUILD_BUG_ON(sizeof(old) != 8);						\
	old.lock_count = READ_ONCE(lockref->lock_count);			\
	//如果已经是lock的状态，走不到SUCCESS，还是会回退到原始方案
	while (likely(arch_spin_value_unlocked(old.lock.rlock.raw_lock))) {  	\
	    //说明已经是未加锁状态
	    //获取上一个状态
		struct lockref new = old;					\
		//对上一个状态做操作，对于 refcount_get来说，就是new.count++
		CODE								\
		//===(1)===
		//对比lock_count, 有没有什么变化，没有变化，直接更新 lock_count.
		if (likely(try_cmpxchg64_relaxed(&lockref->lock_count,		\
						 &old.lock_count,		\
						 new.lock_count))) {		\
			SUCCESS;						\
		}								\
		if (!--retry)							\
			break;							\
	}									\
} while (0)
```

> [!note] 对于(1) 来说，更新`refcount`其实仅仅是更新了`lockref->count` 部分，并未修改`lockref->lock`