---
created: 2026-09-28T21:23:13+08:00
modified: 2026-10-23T13:13:55+08:00
---
> [!summary] `fast_page_fault` 用来处理 **在不加 任何 `mmu_lock`的情况下， 能通过 ==原子操作== fix 的 page fault**
> > [!note] 仅加 rcu lock

首先，我们需要思考下什么样的改动适合 不加`mmu_lock`处理:
1. 不能引起整颗 sp tree 映射变更:  因为zap流程会在加写锁情况下处理整颗树，如果是这样的流程，至少应该加读锁，所以不能 fix **real** not present.
2. 不能处理indirect map. 因为indirect map 要处理rmap。(<mark style="background:#fdbfff">这个有待研究</mark>)
3. 适合 write protect. 首先  A/D bit track 。fix来非常简单，只需要通过原子操作 set writable bit. 另外，其不会和zap流程冲突，即便是已经zap的page，由于rcu的保护，wp 流程也能安全处理

> [!notion] 这里还需要再思考下


# 注释解释
```
	/*
	 * #PF can be fast if:
	 *
	 * 1. The shadow page table entry is not present and A/D bits are
	 *    disabled _by KVM_, which could mean that the fault is potentially
	 *    caused by access tracking (if enabled).  If A/D bits are enabled
	 *    by KVM, but disabled by L1 for L2, KVM is forced to disable A/D
	 *    bits for L2 and employ access tracking, but the fast page fault
	 *    mechanism only supports direct MMUs.
	 * 2. The shadow page table entry is present, the access is a write,
	 *    and no reserved bits are set (MMIO SPTEs cannot be "fixed"), i.e.
	 *    the fault was caused by a write-protection violation.  If the
	 *    SPTE is MMU-writable (determined later), the fault can be fixed
	 *    by setting the Writable bit, which can be done out of mmu_lock.
	 */
	if (!fault->present)
		return !kvm_ad_enabled();
	/*
	 * Note, instruction fetches and writes are mutually exclusive, ignore
	 * the "exec" flag.
	 */
	return fault->write;
```

下面 PF 可以被fast处理:
1. 