---
modified: 2026-10-26T16:07:39+08:00
share_link: https://share.note.sx/k2a95ynb#MjWYa5lypFIxYY8vuwEC8Q
share_updated: 2026-10-26T17:46:31+08:00
---

* [x] x86 family model， Stepping ID ✅ 2026-10-26

# x86 {family, model, stepping id}

```cpp
identify_cpu
=> generic_identify
   => if (!have_cpuid_p())
      \> identify_cpu_without_cpuid(c);
   /* cyrix could have cpuid enabled via c_identify()*/
   // cyrix_identify() 可能会 enable cpuid，所以在次执行下面的have_cpuid_p(), 可能返回true.
   => if (!have_cpuid_p())
      => return

   //走到这里说明能通过cpuid 获取 cpu vendor id, family, model 等信息

   => cpu_detect(c)
   	  => cpuid(0x00000000, (unsigned int *)&c->cpuid_level,
	          (unsigned int *)&c->x86_vendor_id[0],
	          (unsigned int *)&c->x86_vendor_id[8],
	          (unsigned int *)&c->x86_vendor_id[4]);
	  //family 4 表示intel，为默认值
	  => c->x86 = 4;
	  //通过 cpuid_level 1 获取 {family, model, stepping}
      => if (c->cpuid_level >= 0x0000 0001)
         \> cpuid(0x00000001, &tfms, &misc, &junk, &cap0);
		 => c->x86		= x86_family(tfms);
		 => c->x86_model	= x86_model(tfms);
		 => c->x86_stepping	= x86_stepping(tfms);
   => get_cpu_vendor(c)
      //通过x86_vendor_id, 查询 cpu_devs[]，找到对应的 cpu_dev 赋值到 this_cpu
      => if (i = 0; i < X86_VENDOR_NUM; i++)
         => if (!strcmp(v, cpu_devs[i]->c_ident[0]) || (cpu_devs[i]->c_ident[1] &&
		            !strcmp(v, cpu_devs[i]->c_ident[1])))
		    \> this_cpu = cpu_devs[i]
		    //NOTE: 这个值是kernel 自定义的值 E.g: X86_VEDNOR_AMD 2
		    => c->x86_vendor = this_cpu->c_x86_vendor;
		    => return
```

`cpu_devs[]` 数组怎么来的呢 ?

首先, `cpu_dev` 通过`cpu_dev_register()` 注册:

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux/v7.1-rc3/arch/x86/kernel/cpu/cpu.h"
LINES: "36-39"
TITLE: "cpu_dev_register"
FONT_SIZE: 12
COMMENTS:
```

其作用是将指向被注册的`cpu_dev`指针,  注册`.x86_cpu_dev.init` 中。

而`init_cpu_devs()` 函数，则是从这个section中提取这些指针, 最多提取`X86_VENDOR_NUM`

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux/v7.1-rc3/arch/x86/kernel/cpu/common.c"
LINES: "1864-1877"
TITLE: "init_cpu_devs"
FONT_SIZE: 12
COMMENTS:
```

HYGON `cpu_dev` 示例:

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux/v7.1-rc3/arch/x86/kernel/cpu/hygon.c"
LINES: "263-270"
TITLE: "HYGON CPU DEV"
FONT_SIZE: 12
COMMENTS:
```

# Hygon 3G, 4G {family, model}

| cpu 型号 | family | model | model name                       |
| ------ | ------ | ----- | -------------------------------- |
| 7390   | 24     | 3     | Hygon C86 7390 32-core Processor |
| 5480   | 24     | 6     | Hygon C86-4G (OPN:5480)          |

> [!notion] 看起来 hygon 3G 各个子型号cpu 共用 cpu model，而 hygon 4G 子型号cpu 看起来, 拥有独立的cpu model

> [!done] 从上面信息看，commit 中提到的 Hygon Model `0x4-0x8` or `Model 4h` or `6h-fh`, 均指的是 `hygon 4G`


# openeuler issue 分类

* 性能问题issue
	* [Hygon-4G 7480处理器stream copy测试结果偏低 -- 性能低于 7380](https://gitcode.com/openeuler/kernel/issues/7573) （<mark style="background:#ff4d4f">需要重点关注这个，需要测试判断是否有性能回退</mark>)


* `openeuler 2403 sp1` 中已经合入的commit

| openeuler issue                                                                                                                                                                                                                                                                                                                                          | openeuler PR                                                   | 合入版本<br/>(6.6.0-xxx)             | 合入日期       | openeuler 2403 sp1 是否合入 | 影响模块     | patch 分析 |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------- | ---------- | ----------------------- | -------- | -------- |
| [【OLK-6.6】Support Hygon family 18h model 4h IOAPIC](https://gitee.com/openeuler/kernel/issues/I8U3GP)                                                                                                                                                                                                                                                    | [3834](https://gitee.com/openeuler/kernel/pulls/3834)          | 9.0.0                            | 2024.01    | Y                       |          |          |
| [【OLK-6.6】Support Hygon family 18h model 4h northbridge](https://gitcode.com/openeuler/kernel/issues/2099)                                                                                                                                                                                                                                               | [3837](https://gitcode.com/openeuler/kernel/pull/3837)         | 9.0.0                            | 2024.01.26 |                         |          |          |
| [【OLK-6.6】 Hygon family 18h model 6h~fh L3 PMU config incorrect issue fix](https://gitcode.com/openeuler/kernel/pull/14259/commit)                                                                                                                                                                                                                       | [127](https://gitcode.com/openeuler/kernel/issues/127)         | 79.0.0                           | 2025.02.20 |                         | PMU      |          |
| [【OLK-6.6】Fix cache-* events for Hygon family 18h](https://gitcode.com/openeuler/kernel/issues/127)                                                                                                                                                                                                                                                      | [14939](https://gitcode.com/openeuler/kernel/pull/14939)       | 79.0.0                           | 2025.02.26 |                         | PMU      |          |
| [1. fix some variable width for Hygon family 18h model 4h](https://gitcode.com/openeuler/kernel/issues/60)<br/>[2. Fix the cs id in address translate process for hygon processor](https://gitcode.com/openeuler/kernel/issues/64)<br/>[3. fix the interleave num of dies for hygon family 18h model 6h](https://gitcode.com/openeuler/kernel/issues/54) | [15235](https://gitcode.com/openeuler/kernel/pull/15235)       | 93.0.0                           | 2025.05.27 |                         | edac     |          |
| 【OLK-6.6】 KVM: SVM: Disable AVIC IPI virtualization on Hygon Family 18h (erratum #1235)                                                                                                                                                                                                                                                                  | [1235](https://gitcode.com/openeuler/kernel/pull/24758/commit) | 较新，暂无(???不知道为什么没有关联到，应该最新版本已经带了) | 2026.07.11 |                         | KVM virt |          |
| [【OLK 6.6】x86/cpu/hygon: Adjust CPU mitigations MSR handling for newer models](https://gitcode.com/openeuler/kernel/issues/9450)                                                                                                                                                                                                                         | [24087](https://gitcode.com/openeuler/kernel/pull/24087)       | 163.0.0.148                      | 2026.07.06 |                         |          |          |
| [【OLK-6.6】 Backport Upstream patches of Hygon Platform QoS](https://gitcode.com/openeuler/kernel/issues/9197)                                                                                                                                                                                                                                            | [22730](https://gitcode.com/openeuler/kernel/pull/22730)       | 152.0.0.142                      | 2026.05.22 |                         | PQOS     |          |
| [添加对海光处理器die id解析支持](https://gitcode.com/openeuler/kernel/issues/9333)                                                                                                                                                                                                                                                                                   | [23518](https://gitcode.com/openeuler/kernel/pull/23518)       | 157.0.0.143                      | 2026.06.04 |                         |          |          |
|                                                                                                                                                                                                                                                                                                                                                          |                                                                |                                  |            |                         |          |          |

# 参考链接
* [海光 C86 全系列 CPU 参数表](http://www.pzz.cn/?id=36)


*
* [x86/cpu/hygon: Fix node ID overflow for Hygon models 0x4-0x8](https://gitcode.com/openeuler/kernel/pull/23509)
* [【OLK-6.6】Hygon: KVM: backport guest memory from v6.8 to OLK-6.6(guest memfd)](https://gitcode.com/openeuler/kernel/issues/6734)
* [【OLK-6.6】 关闭CONFIG_VFIO，编译内核会报错](https://gitcode.com/openeuler/kernel/issues/7733)
* [Fix the cs id in address translate process for hygon processor](https://gitcode.com/openeuler/kernel/issues/64)
* [【OLK-6.6】Hygon family 18h model 6h~fh L3 PMU bugfix](https://gitcode.com/openeuler/kernel/issues/240)
* [【OLK-6.6】Add support for Hygon family 18h model 4h-7h and 10h DF PMU](https://gitcode.com/openeuler/kernel/issues/966)