# UFFD API


| API NAME        | 返回值        | 参数              | 作用               |
| --------------- | ---------- | --------------- | ---------------- |
| userfaultfd()   | fd         | flags           | 创建一个新的uffd 文件描述符 |
| 下面均为IOCTL()接口   |            |                 |                  |
| UFFDIO_REGISTER | 是否注册<br>成功 | uffdio_register | 将一段 VA注册到UFFD    |
|                 |            |                 |                  |

# 数据结构

## uffdio_register
| 成员     | 类型                            | 作用              |
| ------ | ----------------------------- | --------------- |
| range  | uffdio_range:<br>{start, len} | 描述本次注册的VA range |
| mode   | u64                           | 下文讲             |
| ioctls | u64                           |                 |


* mode 会选择跟踪哪些类型的page fault，具体值如下

| mode                         | 物理页是否存在 | PTE状态<br>P(present)<br>W(writeable) |
| ---------------------------- | ------- | ----------------------------------- |
| UFFDIO_REGISTER_MODE_MISSING | N       | -                                   |
| UFFDIO_REGISTER_MODE_WP      | Y       | -                                   |
| UFFDIO_REGISTER_MODE_MINOR   | Y       | P                                   

## uffdio_copy

| 成员   | 类型  | 作用  |
| ---- | --- | --- |
| dst  |     |     |
| src  |     |     |
| len  |     |     |
| mode |     |     |
| copy |     |     |

* mode
	* UFFDIO_COPY_MODE_DONTWAKE
	* UFFDIO_COPY_MODE_WP
# API
## usefaultfd()
```cpp
SYSCALL_usefaultfd()
=> ctx = kmem_cache_alloc(userfaultfd_ctx_cachep, GFP_KERNEL);
=> ctx->mm = current->mm;
//申请一个 anon inode
=> FD_PREPARE(fdf, flags & UFFD_SHARED_FCNTL_FLAGS,
		   anon_inode_create_getfile("[userfaultfd]", 
		   &userfaultfd_fops, ctx,
	       O_RDONLY | (flags & UFFD_SHARED_FCNTL_FLAGS),
					     NULL));
=> fd_prepare_file(fdf)->f_mode |= FMODE_NOWAIT;
```



## UFFDIO_REGISTER
```cpp
userfaultfd_register
# 根据 args::uffdio_register::mode 设置 vm_flags临时变量
=> vm_flags = VM_UFFD_MISSING ?|VM_UFFD_WP?|VM_UFFD_MINOR?
# 找到要操作的vma range
=> vma_iter_init(&vmi, mm, start);
# 这个是获取到了起始的vma
=> vma = vma_find(&vmi, end);
=> userfaultfd_register_range()
   # 遍历每一个vma
   => for_each_vma_range(vmi, vma, end) {
        # 先将老的 vma->flags 中关于 __VMA_UFFD_FLAGS （也就是上面提到的
        # 三个flags clear，在set 新设置的
   		new_vma_flags = vma->flags;
   		vma_flags_clear_mask(&new_vma_flags, __VMA_UFFD_FLAGS);
		vma_flags_set_mask(&new_vma_flags, vma_flags);
		##
		# TODO
		# 大概的作用是将 vm_flags设置到 vma->flags
		##
		vma = vma_modify_flags_uffd(, &new_vma_flags)
		userfaultfd_set_ctx(vma, ctx, vm_flags);
      }
```

> [!summary] 我们可以暂认为 `UFFDIO_REGISTER` 的作用是将用户态传递过来的`vm_flags` 注册到内核的`vma->flags`

# UFFDIO_COPY
