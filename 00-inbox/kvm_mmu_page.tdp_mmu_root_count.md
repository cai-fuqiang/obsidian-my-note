---
created: 2026-09-28T13:28:22+08:00
modified: 2026-09-30T15:05:23+08:00
---
# 作用

该变量是一个refcount，表示vcpu引用该root 的次数。

# 初始化 &&  get_refcount
在alloc root时，如果 `kvm` 会查看当前 `kvm->arch.tdp_mmu_roots` 链表中，有没有  和当前请求的 `role` 相同的 `sp`, 如果有，直接引用返回。 流程如下:

```sh
mmu_alloc_direct_root
=> kvm_tdp_mmu_alloc_root
   => kvm_tdp_mmu_alloc_root
```

`kvm_tdp_mmu_alloc_root`展开

```sh
kvm_tdp_mmu_alloc_root
=> read_lock(&kvm->mmu_lock)
   # 这里面会get_root
   # 见 附录 A.1
   # ==(1)==
   => for_each_valid_tdp_mmu_root_yield_safe()
      => if (root->role.word == role.word)
         => goto out_read_unlock
=> spin_lock(&kvm->arch.tdp_mmu_page_lock)
# ===(2)===
=> list_for_each_entry(root, &kvm->arch.tdp_mmu_roots, link)
   => if (root->role.word == role.word && !WARN_ON_ONCE(!kvm_tdp_mmu_get_root(root)))
      => goto out_spin_unlock
# 如果再没找到，说明，就是没有。
# ===(3)===
=> root = tdp_mmu_alloc_sp()
=> tdp_mmu_init_sp(root)
# 注意! 这里赋值为2, 说明一个是当前 `vcpu` 引用, 另一个是tdp mmu 本身的引用
=> refcount_set(&root->tdp_mmu_root_count, 2);
=> list_add_rcu(&root->link, &kvm->arch.tdp_mmu_roots);
=> spin_unlock(&kvm->arch.tdp_mmu_page_lock) # out_spin_unlock
=> read_unlock(&kvm->mmu_lock) # out_read_unlock
=> mmu->root.hpa = __pa(root->spt)
=> mmu->root.pgd = 0
```
1. 在 **加`kvm->mmu_lock`==读锁==的情况下，使用`for_each_valid_tdp_mmu_root_yield_safe()` 来遍历每一个root**, 其目的是，通过读锁 和free root 流程互斥同时，避免使用`tdp_mmu_page_lock` 来强制串行vcpu同时获取一个root，例如 vcpu启动流程(boot vcpu, secondary vcpu) 。**请注意`for_each_valid_tdp_mmu_root_yield_safe` 循环体中，==已经对`root` get refcount==.**
2. 如果没有获取到，再通过加`kvm->arch.tdp_mmu_page_lock`后，再遍历一次 `tdp_mmu_root`, 如果再没有满足的root，说明其他的vcpu 也没有申请。那就由该vcpu申请
3. 该vcpu申请 `root sp`, 并将`tdp_mmu_root_count` 初始化为==2==. 表示tdp mmu 本身引用一次外，该vcpu 引用一次。

## put_refcount

该流程主要发生在`vcpu` 不再对当前root引用, 例如下面流程:

```sh
vcpu_enter_guest
=> if (kvm_check_request(KVM_REQ_MMU_FREE_OBSOLETE_ROOTS, vcpu))
   => kvm_mmu_free_obsolete_roots(vcpu);
      => __kvm_mmu_free_obsolete_roots(,root_mmu)
      => __kvm_mmu_free_obsolete_roots(,guest_mmu)
         => kvm_mmu_free_roots(kvm, mmu, roots_to_free);
            => read_lock(&kvm->mmu_lock);
            => mmu_free_root_page(kvm, &mmu->root.hpa, &invalid_list);
               => if (is_tdp_mmu_page(sp))
                  => kvm_tdp_mmu_put_root(kvm, sp);
            => read_unlock(&kvm->mmu_lock);
```

在 `vcpu_enter_guest()`时，会检查是否有`MMU_FREE_OBSOLETE_ROOTS`的请求，如果有，将`obsolete_root` 执行`put_root`操作。

`KVM_REQ_MMU_FREE_OBSOLETE_ROOTS` 该req的发起流程见 `A.2`
# 附录
## A.1 for_each_valid_tdp_mmu_root_yield_safe

```cpp
// true 表示 only valid root
#define for_each_valid_tdp_mmu_root_yield_safe(_kvm, _root, _as_id)	\
	__for_each_tdp_mmu_root_yield_safe(_kvm, _root, _as_id, true)

#define __for_each_tdp_mmu_root_yield_safe(_kvm, _root, _as_id, _only_valid)	\
	for (_root = tdp_mmu_next_root(_kvm, NULL, _only_valid);		\
	     ({ lockdep_assert_held(&(_kvm)->mmu_lock); }), _root;		\
	     _root = tdp_mmu_next_root(_kvm, _root, _only_valid))		\
		if (_as_id >= 0 && kvm_mmu_page_as_id(_root) != _as_id) {	\
		} else
```

`tdp_mmu_next_root` 会 **==get next== root，and ==put prev== root**

## A.2 `KVM_REQ_MMU_FREE_OBSOLETE_ROOTS` 发起流程

```sh
kvm_mmu_zap_all_fast
=> write_lock(&kvm->mmu_lock);
=> kvm_tdp_mmu_invalidate_all_roots(kvm);
   => list_for_each_entry(root, &kvm->arch.tdp_mmu_roots, link)
      => if (!root.role.invalid)
         \> root->tdp_mmu_scheduled_root_to_zap = true
         => root->role.invalid = true
## 通知其他的vcpu reload shadow page table and flush tlb，对于 tdp 来说, 仅仅通知对方将引用
## 解除对root的引用计数
=> kvm_make_all_cpus_request(kvm, KVM_REQ_MMU_FREE_OBSOLETE_ROOTS);
## 这个时影子页表流程，可以不关注
=> kvm_zap_obsolete_pages(kvm);
=> write_unlock(&kvm->mmu_lock)
## 用于解除 tdp_mmu 的引用
=> kvm_tdp_mmu_zap_invalidated_roots(kvm);
   => read_lock(&kvm->mmu_lock);
   => for_each_tdp_mmu_root_yield_safe(kvm, root)
      => if !root->tdp_mmu_scheduled_root_to_zap
         \> continue
      => root->tdp_mmu_scheduled_root_to_zap = false;
      ## zap root 将 share 置为 true, 可以通过读锁来释放, 我个人认为，其他的vcpu再
      ## get root时就不会再获取到该root page了。(因为其root 是 invalid)
      => tdp_mmu_zap_root(kvm, root, true);
      => kvm_tdp_mmu_put_root(kvm, root);
   => read_unlock(&kvm->mmu_lock)
```



