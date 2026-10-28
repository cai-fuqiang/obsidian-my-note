---
type: literature
status: reading
category: ACPI spec
summary: SRAT 常用于OSPM早起初始化流程，用来识别“device"见的numa亲核关系
created: 2026-10-28T21:50:09+08:00
modified: 2026-09-04T13:33:33+08:00
QA:
---

# summary

> [!summary]
> `= this.summary`

# 引用

## SRAT 描述了哪些信息

[[ACPI_Spec_6.6.pdf#page=236&selection=4,0,5,46|📖 SRAT 主要用来描述 各种类型的device(CPU/memory other)和 system locality/proximity domains 以及 clock domains 相关连起来]]

如果两个设备在同一个 proximity domain中，可以认为其在物理上就比较"近"。(一个最直接的例子就是同一个 proximity domain 中的CPU, memory 位于同一numa，如下图)

如下图所示，这样就能看出来，`CPU Device 0` 和 `Memory device 1` 位于同一个numa。
![[srat.excalidraw|600]]

这些device 类型如下:
* processor
* memory ranges(including those provided by hot-added memory devices)
* [[ACPI_Spec_6.6.pdf#page=236&selection=17,0,18,25|📖generic initiators]]
* [[ACPI_Spec_6.6.pdf#page=236&selection=22,0,23,8|📖generic ports]]

[[ACPI_Spec_6.6.pdf#page=236&selection=24,0,25,87|📖 在 NUMA platform中， SRAT 提供的信息，可以让OSPM 能够在 OS 还不能 evaluation ACPI namespace时， 获取到NUMA信息，以优化OS]]

> [!todo] 
> 这个还不理解... 为什么 `ACPI namespace` 中成员的获取, 依赖 OS 的初始化流程。
> 我现在能想到的是，`ACPI namespace` 的作用是为了让Table中的成员形成引用关系。这个关系的建立（或者说这个tree的生成），需要OS software 去做）。但是我还是没有想通，为什么非要在这之前做一些 numa相关的配置。

我们这里以`processor, memory range` 两种 设备类型举例:
## Processor Local APIC/SAPIC Affinity Structure(cpu)

![[ACPI_Spec_6.6.pdf#page=237&rect=47,254,584,618|📖 CPU SRAT]]
* **APIC ID**: 用来标识具体的processor
* **Proximity Domain\[7:0\] \[31:8\]**: proximity domain
* **Local SAPIC EID**: <font color="#b7dde8">貌似</font> 是一种特殊的APIC，和APIC/x2APIC 独立。（非x86使用)
## Memory Affinity Structure

![[ACPI_Spec_6.6.pdf#page=237&rect=65,64,554,153|📖 Memory Srat Part1]]
![[ACPI_Spec_6.6.pdf#page=238&rect=63,323,567,731|📖 Memory Srat Part2]]
* **Base Address Low/High**: (见下)
* **Length Low/High**: 因为要标识memory range，所以由 `{Base address, Length}`标识范围 `[Base Address, Base Address + length]`
* **Proximity Domain\[31,0\]**:  proximity domain
# related

## 可提炼的永久笔记
- [ ]
## 其他引用笔记

# TODO