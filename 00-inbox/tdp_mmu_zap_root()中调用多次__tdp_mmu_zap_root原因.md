---
created: 2026-09-28T15:51:32+08:00
modified: 2026-09-30T15:06:37+08:00
---
# 代码
```
tdp_mmu_zap_root
=> rcu_read_lock()
=> 	if (!IS_ENABLED(CONFIG_KVM_PROVE_MMU))
	\> __tdp_mmu_zap_root(kvm, root, shared, PG_LEVEL_4K);
	=> __tdp_mmu_zap_root(kvm, root, shared, PG_LEVEL_2M);
=> __tdp_mmu_zap_root(kvm, root, shared, PG_LEVEL_1G);
=> __tdp_mmu_zap_root(kvm, root, shared, root->role.level);
=> rcu_read_unlock();
```

为什么会有这么多次调用`__tdp_mmu_zap_root()`， 为什么不能直接调用`__tdp_mmu_zap_root(,,, root->role.level)`。

原因在于 `__tdp_mmu_zap_root()`的遍历方式:
```cpp
static void __tdp_mmu_zap_root(struct kvm *kvm, struct kvm_mmu_page *root,
			       bool shared, int zap_level)
{
	struct tdp_iter iter;

	gfn_t end = tdp_mmu_max_gfn_exclusive();
	gfn_t start = 0;
	//==(1)==
	for_each_tdp_pte_min_level(iter, root, zap_level, start, end) {
retry:
		if (tdp_mmu_iter_cond_resched(kvm, &iter, false, shared))
			continue;

		if (!is_shadow_present_pte(iter.old_spte))
			continue;

		if (iter.level > zap_level)
			continue;
		//==(2)==
		if (!shared)
			tdp_mmu_iter_set_spte(kvm, &iter, SHADOW_NONPRESENT_VALUE);
		else if (tdp_mmu_set_spte_atomic(kvm, &iter, SHADOW_NONPRESENT_VALUE))
			goto retry;
	}
}
```

1. `for_each_tdp_pte_min_level`中的第三个参数为`min_level`，表示tdp遍历过程中，向深度遍历所触及最深的level。其直接控制着循环的次数。例如，如果我们将其设置为 `root->role.level`, 则只遍历 `PGD`, 即遍历512次。
2. 无论是`tdp_mmu_iter_set_spte()`, 还是 `tdp_mmu_set_spte_atomic`, 其都会遍历整个的spte 所在的tree, **完成==递归==的zap动作**。

如果 level 小(例如 4K, 2M) , 则会导致 `for_each_tdp_pte_min_level()` 循环次数变多，执行`tdp_mmu_iter_cond_resched` 次数就会变多（**==执行间隔==也会变短**), 而`tdp_mmu_iter_cond_resched()` 会检测`need_resched()` ，如果检测到为true，**则==释放==rcu lock**, 并主动退出调度。

> [!faq] 为什么1GB的粒度够了?
> 见 `commit 1b6043e8e58468a7c3f2a2469b8834efe8bf5b0a`, 其提到
> 
> ```
> Zapping at 1gb in the first pass is not arbitrary. First and foremost,  
> KVM relies on being able to zap 1gb shadow pages in a single shot when  
> when repacing a shadow page with a hugepage. Zapping a 1gb shadow page  
> that is fully populated with 4kb dirty SPTEs also triggers the worst case  
> latency due writing back the struct page accessed/dirty bits for each 4kb  
> page, i.e. the two-pass approach is guaranteed to work so long as KVM can  
> cleany zap a 1gb shadow page.
> ```
> 大概含义是，KVM支持虚拟机映射1GB大页，很多流程可能都涉及1GB GFN range 的遍历，例如:
> * repacing a shadow page with a hugepage (1GB): 需要zap 1GB shadow page
> * Zapping a 1gb shadow page  that is fully populated with 4kb dirty SPTE: zap 1GB的shadow page,这个shadow page都是由4K-byte的脏spte填充, zap它也需要遍历到所有的4K-byte spte, 并writeback A/D bit to struct page(PG_flags)
> 总之，很多场景都能覆盖以4K-byte粒度遍历1GB 大页中的所有spte

# 相关commit

```
commit 8ca983631f3c4ba16ac70d3310a31316e06f9e36
Author: Sean Christopherson <seanjc@google.com>
Date:   Wed Jan 10 18:00:41 2024 -0800

    KVM: x86/mmu: Zap invalidated TDP MMU roots at 4KiB granularity

commit 1b6043e8e58468a7c3f2a2469b8834efe8bf5b0a
Author: Sean Christopherson <seanjc@google.com>
Date:   Sat Feb 26 00:15:39 2022 +0000

    KVM: x86/mmu: Zap roots in two passes to avoid inducing RCU stalls
```