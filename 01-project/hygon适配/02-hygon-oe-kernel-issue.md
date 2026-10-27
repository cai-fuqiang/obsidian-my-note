---
share_link: https://share.note.sx/cq3wp1sq#mQUZy7nJukANSVyLOa2i9A
share_updated: 2026-10-27T18:04:33+08:00
---
# openeuler issue/PR 分类

> [!note] 本文中的issue获取方式
> 在openeuler issue搜索栏中搜索hygon。
> 
> **另外本文并未搜索PR，或者爬commit message**

## openeuler 2403 sp1 (73.xx) 未合入的issue

| openeuler issue                                                                                                                                                                                                                                                                                                                                          | openeuler PR                                                     | 合入版本<br/>(6.6.0-xxx) | 合入日期        | 影响模块                                                                                                          | patch 是否合入 |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | -------------------- | ----------- | ------------------------------------------------------------------------------------------------------------- | ---------- |
| [1. fix some variable width for Hygon family 18h model 4h](https://gitcode.com/openeuler/kernel/issues/60)<br/>[2. Fix the cs id in address translate process for hygon processor](https://gitcode.com/openeuler/kernel/issues/64)<br/>[3. fix the interleave num of dies for hygon family 18h model 6h](https://gitcode.com/openeuler/kernel/issues/54) | [15235](https://gitcode.com/openeuler/kernel/pull/15235)         | 93.0.0               | 2025.05.27  | edac 相关，建议合入                                                                                                  | Y          |
| [【OLK-6.6】 Hygon: EDAC/amd64: Fix the address translation issue for hygon family 18h model 4h](https://gitcode.com/openeuler/kernel/issues/7846 "[OLK-6.6] Hygon: EDAC/amd64: Fix the address translation issue for hygon family 18h model 4h")                                                                                                          | [20290](https://gitcode.com/openeuler/kernel/pull/20290)         | 139.0.0              | 2026.02.11  | EDAC<br><br>fix 34ff52f03e1f EDAC/amd64: Correct the address translation for hygon family 18h model 4h(上一个PR) | Y          |
| [海光处理器NB 驱动以及被NB 影响的EDAC 、K10temp驱动修复](https://gitcode.com/openeuler/kernel/issues/9334 "海光处理器NB 驱动以及被NB 影响的EDAC 、K10temp驱动修复")                                                                                                                                                                                                                          | [23554](https://gitcode.com/openeuler/kernel/pull/23554)         | 165.0.0.145          | 2026.06.11  | edac                                                                                                          | Y          |
| [Hygon Family 18h 上 AVIC IPI 虚拟化可能导致 guest vCPU hang](https://gitcode.com/openeuler/kernel/issues/9595)                                                                                                                                                                                                                                                  | [24758](https://gitcode.com/openeuler/kernel/pull/24758)         | 未找到                  | 2026.08.12  | <mark style="background:#ff4d4f">KVM virt NOTE: 这是一个挺严重的CVE（硬件问题) 建议合入</mark>                                 | Y          |
| [【OLK 6.6】x86/cpu/hygon: Adjust CPU mitigations MSR handling for newer models](https://gitcode.com/openeuler/kernel/issues/9450)                                                                                                                                                                                                                         | [24087](https://gitcode.com/openeuler/kernel/pull/24087)         | 163.0.0.148          | 2026.07.06  | spec_ctrl 相关                                                                                                  | Y          |
| [【Hygon】 【OLK-6.6】【Bugfix】 Fix memory bandwidth counter width for Hygon QoS](https://gitcode.com/openeuler/kernel/issues/6669 "[Hygon] [OLK-6.6] [Bugfix] Fix memory bandwidth counter width for Hygon QoS")                                                                                                                                             | [19005](https://gitcode.com/openeuler/kernel/pull/19005)         |                      | 2026.02.11  | PQOS(BugFix建议合入)                                                                                              | Y          |
| [【OLK-6.6】 Backport Upstream patches of Hygon Platform QoS](https://gitcode.com/openeuler/kernel/issues/9197)                                                                                                                                                                                                                                            | [22730](https://gitcode.com/openeuler/kernel/pull/22730)         | 152.0.0.142          | 2026.05.22  | PQOS 相关建议合入                                                                                                   | Y          |
| [海光处理器关闭smt和numa node panic问题](https://gitcode.com/openeuler/kernel/issues/9330)                                                                                                                                                                                                                                                                         | [23509](https://gitcode.com/openeuler/kernel/pull/23509/discuss) | 156.0.0.146          | 2026.06.04  | <mark style="background:#ff4d4f">关闭SMT和NUMA node 后，会触发PANIC，虽然没有该场景，但是毕竟是BUG建议合入）</mark>                      | Y          |
| [添加对海光处理器die id解析支持](https://gitcode.com/openeuler/kernel/issues/9333)                                                                                                                                                                                                                                                                                   | [23518](https://gitcode.com/openeuler/kernel/pull/23518)         | 157.0.0.143          | 2026.06.04  | 支持Hygon 平台获取die ID                                                                                            | Y          |
| [【OLK-6.6】 关闭CONFIG_VFIO，编译内核会报错](https://gitcode.com/openeuler/kernel/issues/7733)                                                                                                                                                                                                                                                                      | [15438](https://gitcode.com/openeuler/kernel/pull/15438)         | 83.0.0               | 2025.03.12  | 关闭VFIO CONFIG后，编译报错，暂不合入                                                                                      | N          |
| [【Hygon】fix performance regression for hygon platform](https://gitcode.com/openeuler/kernel/issues/9718 "[Hygon]fix performance regression for hygon platform")                                                                                                                                                                                          | [25686](https://gitcode.com/openeuler/kernel/pull/25686)         | 165.0.0.150          | 2026.08.05  | <mark style="background:#ff4d4f">性能问题，在开启smt是需要disable mwait  </mark>                                         | Y          |
| [【OLK-6.6】 x86/fpu: Fix switch_kernel_fpu_prepare in Hygon non-atomic NT copy path](https://gitcode.com/openeuler/kernel/issues/9016 "[OLK-6.6] x86/fpu: Fix switch_kernel_fpu_prepare in Hygon non-atomic NT copy path")                                                                                                                                | [21899](https://gitcode.com/openeuler/kernel/pull/21899)         | 149.0.0              | 2026.04.24  | fpu(Bugfix建议合入)                                                                                               | Y          |
| [【OLK-6.6】Add support for perf c2c/mem for Hyg[【OLK-6.6】Add support for perf c2c/mem for Hygon](https://gitcode.com/openeuler/kernel/issues/7065 "【OLK-6.6】Add support for perf c2c/mem for Hygon")on](https://gitcode.com/openeuler/kernel/issues/7065 "【OLK-6.6】Add support for perf c2c/mem for Hygon")                                               | [17578](https://gitcode.com/openeuler/kernel/pull/17578)         | 为看到何合入release        | 2025.08.26  | PMU（建议合入)                                                                                                     | Y          |
| [Hygon: Get CPU LLC ID from CPUID 0x8000001d in guest for Hygon processors](https://gitcode.com/openeuler/kernel/issues/8428 "Hygon: Get CPU LLC ID from CPUID 0x8000001d in guest for Hygon processors")                                                                                                                                                | [20273](https://gitcode.com/openeuler/kernel/pull/20273)         | 139.0.0              | 2026.02.06  | BugFix KVM<br><br>Guest kernel patch 暂不合入                                                                     | N          |
| [【OLK 6.6】Use Hygon IBRS and IBPB rather than software-based mitigation to mitigate Retbleed and SRSO.](https://gitcode.com/openeuler/kernel/issues/8448 "[OLK 6.6]Use Hygon IBRS and IBPB rather than software-based mitigation to mitigate Retbleed and SRSO.")                                                                                        | [8448](https://gitcode.com/openeuler/kernel/issues/8448)         | 137.0.0              | 2026.02.02  | <mark style="background:#ff4d4f">spec_ctrl相关，可以避免一些软件缓解措施，提升性能，建议合入</mark>                                    | Y          |
| [【OLK-6.6】 Hygon: Fix EDAC decode address failed issue for Hygon Dhyana processor](https://gitcode.com/openeuler/kernel/issues/7850 "[OLK-6.6] Hygon: Fix EDAC decode address failed issue for Hygon Dhyana processor")                                                                                                                                  |                                                                  |                      |             | 第一代CPU，暂不合入                                                                                                   |            |
| [Add support GPIO controller for Hygon processors](https://gitcode.com/openeuler/kernel/issues/7916 "Add support GPIO controller for Hygon processors")                                                                                                                                                                                                  | [15147](https://gitcode.com/openeuler/kernel/pull/15147)         | 83.0.0               | 2025.02.21? | GPIO （合入?)                                                                                                    | Y          |
| [【OLK-6.6】 Hygon: EDAC/amd64: The hash value has a width of 2 bits for Hygon family 18h model 6h](https://gitcode.com/openeuler/kernel/issues/7844 "[OLK-6.6] Hygon: EDAC/amd64: The hash value has a width of 2 bits for Hygon family 18h model 6h")                                                                                                    | [20289](https://gitcode.com/openeuler/kernel/pull/20289)         | 139.0.0              | 2026.01.26  | EDAC(建议合入)                                                                                                    | Y          |
| [Add support for hygon family 18h model 8h](https://gitcode.com/openeuler/kernel/issues/44 "Add support for hygon family 18h model 8h")                                                                                                                                                                                                                  |                                                                  |                      |             | EDAC (for Model 8 暂不合入？)                                                                                      | N          |
| [Add EDAC support for hygon family 18h model 10h](https://gitcode.com/openeuler/kernel/issues/46 "Add EDAC support for hygon family 18h model 10h")                                                                                                                                                                                                      |                                                                  |                      |             | EDAC (for Model 10 暂不合入?)                                                                                     | N          |
| [Add support LS and IF mce types for hygon family 18h model 7h](https://gitcode.com/openeuler/kernel/issues/51 "Add   support LS and IF mce types for hygon family 18h model 7h")                                                                                                                                                                        | [15155](https://gitcode.com/openeuler/kernel/pull/15155)         | 91.0.0               | 2025.05.15  | EDAC for Model 7 建议合入                                                                                         | Y          |
| [Add support to calculate instance id for hygon family 18h model 7h](https://gitcode.com/openeuler/kernel/issues/52 "Add support to calculate instance id for hygon family 18h model 7h")                                                                                                                                                                | [15153](https://gitcode.com/openeuler/kernel/pull/15153)         | 93.0.0               | 2026.05.27  | EDAC for Model 7+建议合入                                                                                         | Y          |
| [fix the waning of northbridge initial failed in guest for Hygon family 18h model 4h](https://gitcode.com/openeuler/kernel/issues/68 "fix the waning of northbridge initial failed in guest for Hygon family 18h model 4h")                                                                                                                              | [15149](https://gitcode.com/openeuler/kernel/pull/15149)         | 83.0.0               | 2025.02.21  | NB(north bridge)<br>消除Guest启动告警。可以不合                                                                          | N          |
| [【6.6】 Add support for Hygon family 18h model 18h](https://gitcode.com/openeuler/kernel/issues/8724 "[6.6] Add support for Hygon family 18h model 18h")                                                                                                                                                                                                  |                                                                  | 149.0.0              | 2026.04.28  | model 18h的各项功能合入(<font color="#ff0000">咱们只适配到Model 7 暂不合入</font>)                                             | N          |



## 下面的PR可能已经合入

| openeuler issue                                                                                                         | openeuler PR                                             | 合入版本<br/>(6.6.0-xxx) | 合入日期       | openeuler 2403 sp1 是否合入 | 影响模块        | patch 是否合入 |
| ----------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- | -------------------- | ---------- | ----------------------- | ----------- | ---------- |
| [【OLK-6.6】Support Hygon family 18h model 4h IOAPIC](https://gitee.com/openeuler/kernel/issues/I8U3GP)                   | [3834](https://gitee.com/openeuler/kernel/pulls/3834)    | 9.0.0                | 2024.01.24 | Y                       | IOAPIC      |            |
| [【OLK-6.6】Support Hygon family 18h model 4h northbridge](https://gitcode.com/openeuler/kernel/issues/2099)              | [3837](https://gitcode.com/openeuler/kernel/pull/3837)   | 9.0.0                | 2024.01.26 | Y                       | NorthBridge |            |
| [【OLK-6.6】Add support for Hygon family 18h model 4h-7h and 10h DF PMU](https://gitcode.com/openeuler/kernel/issues/966) | 未找到                                                      | 48.0.0               | 2024.10.30 | Y                       | PMU         |            |
| [【OLK-6.6】Hygon family 18h model 6h~fh L3 PMU bugfix](https://gitcode.com/openeuler/kernel/issues/240)                  | [14259](https://gitcode.com/openeuler/kernel/pull/14259) | 72.0.0               | 2024.12.21 | Y                       | PMU         |            |
| [【OLK-6.6】Fix cache-* events for Hygon family 18h](https://gitcode.com/openeuler/kernel/issues/127)                     | [14939](https://gitcode.com/openeuler/kernel/pull/14939) | 79.0.0               | 2025.02.26 | Y                       | PMU         |            |
**其他已经合入的补丁，暂不整理**

[【OLK-6.6】Support Hygon family 18h model 4h IOAPIC](https://gitee.com/openeuler/kernel/issues/I8U3GP)
[【OLK-6.6】Hygon family 18h model 6h~fh L3 PMU bugfix](https://gitcode.com/openeuler/kernel/issues/240 "【OLK-6.6】Hygon family 18h model 6h~fh L3 PMU bugfix")
[【OLK-6.6】Support Hygon family 18h model 4h EDAC](https://gitcode.com/openeuler/kernel/issues/2098 "【OLK-6.6】Support Hygon family 18h model 4h EDAC")
[【OLK-6.6】Support Hygon family 18h model 4h k10temp](https://gitcode.com/openeuler/kernel/issues/2097 "【OLK-6.6】Support Hygon family 18h model 4h k10temp")
[【OLK-6.6】Support Hygon family 18h model 4h northbridge](https://gitcode.com/openeuler/kernel/issues/2099 "【OLK-6.6】Support Hygon family 18h model 4h northbridge")
[【OLK-6.6】Support Hygon QoS feature](https://gitcode.com/openeuler/kernel/issues/2100 "【OLK-6.6】Support Hygon QoS feature")
[【OLK-6.6】Support Hygon family 18h model 6h L3 PMU](https://gitcode.com/openeuler/kernel/issues/2102 "【OLK-6.6】Support Hygon family 18h model 6h L3 PMU")
[【OLK-6.6】Support Hygon family 18h model 4h IOAPIC](https://gitcode.com/openeuler/kernel/issues/2101 "【OLK-6.6】Support Hygon family 18h model 4h IOAPIC")
[【OLK-6.6】Support Hygon microcode loading](https://gitcode.com/openeuler/kernel/issues/2103 "【OLK-6.6】Support Hygon microcode loading")
[【OLK-6.6】Support Hygon family 18h model 5h CPU cache](https://gitcode.com/openeuler/kernel/issues/2138 "【OLK-6.6】Support Hygon family 18h model 5h CPU cache")
[【OLK-6.6】Support Hygon family 18h model 4h CPU topology](https://gitcode.com/openeuler/kernel/issues/2105 "【OLK-6.6】Support Hygon family 18h model 4h CPU topology")
[【OLK-6.6】Remove Hygon SMBus IMC detecting](https://gitcode.com/openeuler/kernel/issues/2096 "【OLK-6.6】Remove Hygon SMBus IMC detecting") 
[【OLK-6.6】Support Hygon family 18h model 5h HD-Audio](https://gitcode.com/openeuler/kernel/issues/2094 "【OLK-6.6】Support Hygon family 18h model 5h HD-Audio")
 [Do not serialize MSR accesses on AMD](https://gitcode.com/openeuler/kernel/issues/1744 "Do not serialize MSR accesses on AMD")
# 机密计算相关（暂不考虑合入)

* [support hygon csv3](https://gitcode.com/openeuler/kernel/issues/10113 "support hygon csv3")
* [crypto: ccp: Hygon CSV platform firmw. re management ioctl support](https://gitcode.com/openeuler/kernel/issues/10093 "crypto: ccp: Hygon CSV platform firmware management ioctl support")
* [修复海光vTKM功能可能会导致宿主机内核出现内存泄漏](https://gitcode.com/openeuler/kernel/issues/10034 "修复海光vTKM功能可能会导致宿主机内核出现内存泄漏")
* [Support CSV3_CMD_SET_GUEST_PRIVATE_MEMORY_EX and CSV3_CMD_UPDATE_NPT_EX](https://gitcode.com/openeuler/kernel/issues/9925 "Support CSV3_CMD_SET_GUEST_PRIVATE_MEMORY_EX and CSV3_CMD_UPDATE_NPT_EX")
* [支持CSV2 reboot](https://gitcode.com/openeuler/kernel/issues/9919 "支持CSV2 reboot")
* [Hygon: Add SM3/SM4 driver based on CIS](https://gitcode.com/openeuler/kernel/issues/9819 "Hygon: Add SM3/SM4 driver based on CIS")
* [配置CONFIG_KVM_AMD_SEV=n，编译内核报错arch/x86/kvm/svm/sev.c:2333:17: error: ‘struct hygon_kvm_hooks_table’ has no member named ‘false’](https://gitcode.com/openeuler/kernel/issues/9603 "配置CONFIG_KVM_AMD_SEV=n，编译内核报错arch/x86/kvm/svm/sev.c:2333:17: error: ‘struct hygon_kvm_hooks_table’ has no member named ‘false’")
* [x86编译报错：./include/linux/psp-hygon.h:51:9: error: redeclaration of enumerator ‘CSV3_CMD_LAUNCH_FINISH_EX’](https://gitcode.com/openeuler/kernel/issues/9430 "x86编译报错：./include/linux/psp-hygon.h:51:9: error: redeclaration of enumerator ‘CSV3_CMD_LAUNCH_FINISH_EX’")
* [Hygon：Add support for CPUID leaf 0x8C860000](https://gitcode.com/openeuler/kernel/issues/9068 "Hygon：Add support for CPUID leaf 0x8C860000")  ( SM3 和 SM4 feature detect)
* [Hygon: update ccp-crypto to support sm4-xts/sm4-gcm and model 10h CPU](https://gitcode.com/openeuler/kernel/issues/8690 "Hygon: update ccp-crypto to support sm4-xts/sm4-gcm  and model 10h CPU")
* [【OLK-6.6】修复psp_mutex_lock_timeout超时触发soft lockup警告的问题](https://gitcode.com/openeuler/kernel/issues/7287 "【OLK-6.6】修复psp_mutex_lock_timeout超时触发soft lockup警告的问题")
* [【OLK-6.6】修复虚拟机下使用海光TKM功能可能返回TKM_UNSUPPORTED_CMD错误](https://gitcode.com/openeuler/kernel/issues/7381 "【OLK-6.6】修复虚拟机下使用海光TKM功能可能返回TKM_UNSUPPORTED_CMD错误")
* [Rename the address translation function for hygon family 18h model 4h](https://gitcode.com/openeuler/kernel/issues/7462 "Rename the address translation function for hygon family 18h model 4h")
* [【OLK-6.6】海光：支持用户态通过hygon_psp_resource2设备节点mmap PSP设备的mmio内存](https://gitcode.com/openeuler/kernel/issues/7547 "【OLK-6.6】海光：支持用户态通过hygon_psp_resource2设备节点mmap PSP设备的mmio内存")
* [【OLK-6.6】Hygon: 解决KVM的CSV3虚拟机管理侧与vfio直通设备DMA映射侧潜在的同时锁同一内存页的情况](https://gitcode.com/openeuler/kernel/issues/7554 "【OLK-6.6】Hygon: 解决KVM的CSV3虚拟机管理侧与vfio直通设备DMA映射侧潜在的同时锁同一内存页的情况")
* [【OLK-6.6】海光的机密计算KVM扩展功能接口只在当前虚拟机是海光机密计算虚拟机时才返回有效值](https://gitcode.com/openeuler/kernel/issues/7569 "【OLK-6.6】海光的机密计算KVM扩展功能接口只在当前虚拟机是海光机密计算虚拟机时才返回有效值")
* [【OLK-6.6】海光：重命名海光SM3/SM4的宏定义为X86_FEATURE_HYGON_SM{3,4}](https://gitcode.com/openeuler/kernel/issues/6568 "【OLK-6.6】海光：重命名海光SM3/SM4的宏定义为X86_FEATURE_HYGON_SM{3,4}")
* [【OLK-6.6】Hygon: objtool警告csv3_active()函数存在非安全的跨段调用](https://gitcode.com/openeuler/kernel/issues/197 "【OLK-6.6】Hygon: objtool警告csv3_active()函数存在非安全的跨段调用")
* [【OLK-6.6】Support Hygon Trusted Key Management virtualization](https://gitcode.com/openeuler/kernel/issues/1613 "【OLK-6.6】Support Hygon Trusted Key Management virtualization")
* [【OLK-6.6】Support Trusted computing(TC) feature for hygon CPU](https://gitcode.com/openeuler/kernel/issues/1635 "【OLK-6.6】Support Trusted computing(TC) feature for hygon CPU")
* [Inplement CCP SM2/SM3/SM4 driver for Hygon CPU](https://gitcode.com/openeuler/kernel/issues/1662 "Inplement CCP SM2/SM3/SM4 driver for Hygon CPU")
* [【OLK-6.6】Support reuse ASID feature on Hygon CPUs](https://gitcode.com/openeuler/kernel/issues/1691 "【OLK-6.6】Support reuse ASID feature on Hygon CPUs")
* [【OLK-6.6】Support Hygon DCU passthrough to VMs](https://gitcode.com/openeuler/kernel/issues/1693 "【OLK-6.6】Support Hygon DCU passthrough to VMs")
* [【OLK-6.6】Hygon: Some enhancement and bugfixes for HYGON CSV/CSV2](https://gitcode.com/openeuler/kernel/issues/7968 "【OLK-6.6】Hygon: Some enhancement and bugfixes for HYGON CSV/CSV2")
* [【OLK-6.6】Support DOWNLOAD_FIRMWARE feature for hygon CSV](https://gitcode.com/openeuler/kernel/issues/1697 "【OLK-6.6】Support DOWNLOAD_FIRMWARE feature for hygon CSV")
* [【OLK-6.6】Support PSP identification for Hygon 4th CPU and print secure features when running on Hygon CPUs](https://gitcode.com/openeuler/kernel/issues/1701 "【OLK-6.6】Support PSP identification for Hygon 4th CPU and print secure features when running on Hygon CPUs")
* [【OLK-6.6】Support ioctl interface for Hygon HGSC_CERT_IMPORT API](https://gitcode.com/openeuler/kernel/issues/1703 "【OLK-6.6】Support ioctl interface for Hygon HGSC_CERT_IMPORT API")
* [【OLK-6.6】Support PSP identification for Hygon 2th and 3th CPU](https://gitcode.com/openeuler/kernel/issues/7969 "【OLK-6.6】Support PSP identification for Hygon 2th and 3th CPU")
* [【OLK-6.6】Hygon: KVM: backport guest memory from v6.8 to OLK-6.6(guest memfd)](https://gitcode.com/openeuler/kernel/issues/6734)

# patch 分析 

## [Hygon Family 18h 上 AVIC IPI 虚拟化可能导致 guest vCPU hang](https://gitcode.com/openeuler/kernel/issues/9595)

这是一个硬件的BUG，其最早发现于 amd zen1, zen2(family 17)。而hygon 则是基于zen1 搞的，所以也有这个问题。硬件的bug是，cpu 在硬件模拟ICR write时，不能可靠的发现，IsRunning bit的改动。例如，如果vcpu(1) 被调度到了某个physical cpu上，此时置位IsRunning bit，另一个vcpu(2) 通过vipi的机制发送了一个ipi，但是由于这个硬件BUG，导致vipi miss。导致丢中断。（虽然仅仅是丢中断，但是影响也不小，例如，如果vcpu(1)又被schedout。但是如果没有其他event唤醒，而vcpu (2) 又等待vcpu(1)IPI 处理完成，则会导致vcpu(2) 卡住，严重的可能整个系统hung死）

原文:
> To workaround the erratum, simply disable IPI virtualization, which
prevents KVM from setting IsRunning and thus eliminates the race where
hardware sees a stale IsRunning=1.  As a result, all ICR writes (except
when "Self" shorthand is used) will VM-Exit and therefore be correctly
emulated by KVM.

该补丁仅仅禁用了vipi, 不禁用AVIC,因为AVIC仍然能通过 Posted interrupt加速其他中断，以及IPI的接收端。

原文:
> Disabling IPI virtualization does carry a performance penalty, but
benchmarkng shows that enabling AVIC without IPI virtualization is still
much better than not using AVIC at all, because AVIC still accelerates
posted interrupts and the receiving end of the IPIs.

代码很简单:
```cpp
if (boot_cpu_data.x86 == 0x17 || boot_cpu_data.x86 == 0x18)
   enable_ipiv = false;
```

AMD zen1， Hygon 均不开启ipiv

**参考资料**
* [[AMD-sdm SVM  physical  APIC ID Table|AMD-sdm physical APIC ID table]]


# 其他ISSUE

* 性能问题issue
	* [Hygon-4G 7480处理器stream copy测试结果偏低 -- 性能低于 7380](https://gitcode.com/openeuler/kernel/issues/7573) （<mark style="background:#ff4d4f">需要重点关注这个，需要测试判断是否有性能回退</mark>)
