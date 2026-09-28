---
type: literature
status: reading
category:
summary:
created: 2026-09-24T16:44:00+08:00
modified: 2026-09-24T17:47:34+08:00
QA:
---

# summary

> [!summary]
> `= this.summary`

# 引用

## CR0_GUEST_HOST_MASK 初始化

```sh
init_vmcs
## CR0_GUEST_HOST_MASK
=> vmx->vcpu.arch.cr0_guest_owned_bits = vmx_l1_guest_owned_cr0_bits();
   => bits = KVM_POSSIBLE_CR0_GUEST_BITS;
   => if (!enable_ept) {
         bits &= ~X86_CR0_WP;
      }
=> vmcs_writel(CR0_GUEST_HOST_MASK, ~vmx->vcpu.arch.cr0_guest_owned_bits);
```

`KVM_POSSIBLE_CR0_GUEST_BITS` 定义如下:

```cpp
#define KVM_POSSIBLE_CR0_GUEST_BITS	(X86_CR0_TS | X86_CR0_WP)
```

> [!question] Guest只允许自由操作这两个值么?

在不使用ept(影子页表) 的情况下, guest不能自由设置 `CR0.WP`, 因为该bit控制，分页的 write protect, 在将该bit clear 为0后，允许 $ring_0$ 特权机程序可以写入只读页。而影子页表非常依赖 `WP` 功能，例如使用`WP` track Guest写入。

> [!note]  `CR0.PE`(protection), `CR0.PG`(Paging)  的写入都会trap KVM 模拟

## CR4_GUEST_HOST_MASK初始化

#TODO
```cpp
init_vmcs
=> set_cr4_guest_host_mask
   => vcpu->arch.cr4_guest_owned_bits = KVM_POSSIBLE_CR4_GUEST_BITS &
		~vcpu->arch.cr4_guest_rsvd_bits;
   => if (!enable_ept)
      \> vcpu->arch.cr4_guest_owned_bits &= ~X86_CR4_TLBFLUSH_BITS;
      => vcpu->arch.cr4_guest_owned_bits &= ~X86_CR4_PDPTR_BITS;
   => if (is_guest_mode(&vmx->vcpu)) ...
   => vmcs_writel(CR4_GUEST_HOST_MASK, ~vcpu->arch.cr4_guest_owned_bits);
```

`CR4` 的某些bit 受 `CPUID` 控制, 例如 `CR4.LA57` 等等。所以 `arch.cr4_guest_rsvd_bits`的值受cpuid影响。

```sh
kvm_vcpu_after_set_cpuid
=> vcpu->arch.cr4_guest_rsvd_bits =
	    __cr4_reserved_bits(guest_cpuid_has, vcpu);
   => u64 __reserved_bits = CR4_RESERVED_BITS;
   ...
   => if (!cpu_has(__c, X86_FEATURE_CR4_LA57))
      => __reserved_bits |= X86_CR4_LA57;
```
# related

## 其他引用笔记

* [[Guest Host Masks and Read Shadows for CR0&CR4]]

# TODO