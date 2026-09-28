---
type: literature
status: reading
category: pvm_feature_detect
summary: PVM Guest 通过`pvm_detect()`函数探测PVM_GUEST feature。该函数获取了裸机上的rflags, cs segment selector用来判断是否满足PVM guest的特征，同时获取 `KVM_CPUID_SIGNATURE` cpuid 来判断是否是KVM
created: 2026-09-22T14:35:30+08:00
modified: 2026-09-24T17:48:50+08:00
QA:
  - How to detect X86_FEATURE_KVM_PVM_GUEST?
share_link: https://share.note.sx/g3un5gd0#NQ5A+84dssyZwPwX8P3Ogg
share_updated: 2026-09-22T15:12:50+08:00
---

# summary

> [!summary]
> `= this.summary`

# 引用

在 `pvm kernel`初始化早期, 通过`pvm_range_end` 来判断是否可以使能`X86_FEATURE_KVM_PVM_GUEST` cap.

```
pvm_early_setup
=> if (!pvm_range_end)
   \> return
=> 	setup_force_cpu_cap(X86_FEATURE_KVM_PVM_GUEST);
```

`pvm_range_end`，表示 $PVM$ hypervisor 给 $PVM$ guest 预留的虚拟内存区间的最高地址。

而在下面路径中会赋值 `pvm_range_end`:
```sh
pvm_update_pgtable
=> if (!pvm_detect())
   \> return
=> pvm_relocate_kernel(&pvh_bootparams);
   # 如果`pvm_detect()` 返回false, 则直接返回
   => if (pvm_range_end || !pvm_detect())
      \> return
   => detect_pvm_range
      \> pvm_range_end = xxx
```

**所以, `pvm_detect()`是探测pvm guest feature的核心function**

`pvm_detect()` 包含三个核心流程:
* 从硬件获取 `rflags`，判断其是否开中断, 如果没开中断则说明运行在 `KVM` 或者裸机。
* 从硬件获取 segment selector $CS.RPL$ 判断其是否在 $ring_{3}$, 如果没在$ring_{3}$说明没有运行在 $PVM$
* 判断 `KVM_CPUID_SIGNATURE` cpuid 获取的值是否是 `KVM_SIGNATURE`, 如果没有说明不是基于 $KVM$ 实现的 $PVM$(may be $xen$ ? 没错就是这么自信, 现在基于 $KVM$ 接口实现的半虚拟化著名加速器只有 $PVM$, 这么霸道的判断了，怎么啦？？)

> [!faq] 关于 pvm 执行 cpuid`KVM_CPUID_SIGNATURE` , **==必须==用 `pvm_cpuid`**(instead NATIVE cpuid instruction)
>
> 由于`cpuid()`指令可以在用户态执行, $PVM$ hypervisor 期望某些 $PVM$ guest 某些 CPUID 和 native machine不一样（也就是和直接通过cpuid获取的不一样）, 这时就需要模拟。例如，这里的 `KVM_CPUID_SIGNATURE`。
> 举两个 $PVM$ hypervisor`KVM_CPUID_SIGNATURE` 不是 `KVM_SIGNATURE` 的例子:
> * $PVM$ hypervisor run bare
> * $PVM$ hypervisor run $L1$ based `KVM_CPUID_SIGNATURE` is `NULL` or `XenVMMXenVMM`(xen) $L0$ hypervisor

## 可提炼的永久笔记
- [ ] 
## 其他引用笔记

# TODO
* [ ] `pvm_cpuid()` 原理解析 📅 2026-09-23
* [ ] `KVM_SIGNATURE` feature相关代码走读 📅 2026-09-23