---
created: 2026-09-23T10:04:42+08:00
modified: 2026-09-24T20:06:14+08:00
---
# background

JANUS MMU 同嵌套虚拟化(nest ept), 影子页表(ept)一样，在一个vcpu下可能有多个 mmu 切换。但是和影子页表和嵌套虚拟化不同的是:
* Nest EPT/SPT 对 Guest无感，全部由Hypervisor维护其生命周期, 而JANUS mmu 通过JANUS hypervisor API 控制 JANUS MMU 页表的生命周期 
* NEST EPT/SPT 的 mmu的切换，都会trap hypervisor，由 hyper进行切换。而 JANUS mmu 则可以通过 `VMFUNC EPTP switching` hardware feature 完成切换.
* ...(待补充)

所以，在复用原有的 `kvm_mmu` 框架上可能存在困难.
# plan

## 数据结构设计
### struct kvm_mmu
仍然复用原有的 `kvm_mmu` 的框架.
* `root_mmu`: use for non-nested L1
* `guest_mmu`: L1 MMU when use for nested.
* `mmu.prev_roots`:   remain keep KVM_MMU_NUM_PREV_ROOTS size. 仅表示 引用。在free_roots时, 暂时不要像嵌套虚拟化一样，直接把 child 释放（也可以释放, 待考虑 ).
###  全局变量
* [x] 增加全局的  `{janus_index, EPTP_root}` 数组。 ✅ 2026-09-24

## 流程设计
* `mmu_init`: 流程不变
* `switch guest mmu` 
	* 当`vm-exit` 时，根据当前 `VMCS.EPTP` 是否等于 `vcpu.arch.mmu` 选择切换 `mmu`
	* 模拟 `vmfunc` 指令，用于不支持 `vmfunc`的平台，直接切换`vcpu.arch.mmu`(也可以不做， 毕竟vcpu.arch.mmu 用于pagefault, 仅在pf的时候处理)
	* 流程:
		* 仿照: `nested_ept_init_mmu_context` 初始化`guest_mmu`
		* `inject_page_fault` 重构: 选择注入 `#VE`, 而并非 `EPT violation`

## 其他流程
* EPT violation
	* 在 `EPT violation`时，需要检测当前的 `VMCS.EPTP` value, 切换完成 `prev_roots` switch
	* 检测如果 `EPT violation` 如果来自L2,  则需要 注入 `#VE`, 但是如果发现 EPT violation 来自 `L2`，并且该地址位于`switcher` 切换 `EPT01`
	* 关于 WP 的处理，目前仅考虑 直接讲 `#PF` 注入虚拟机, 来报告guest 写入了需要保护的资源（例如, shadow root / switcher and related $GPT_{L1}$ )
* VMFUNC emulate function： 
	* Goal 
		* 我们期望在 支持VMFUNC 的CPU中，支持VMFUNC, 以用于 EPTP switching
		* 但是，我们也期望在不支持 VMFUNC 的CPU中，暴露 VMFUNC feature。以用于Guest 只调用VMFUNC来切换EPTP
	* VMFUNC 学习

# 限制
* janus_mmu 只作用于