---
type: literature
status: reading
category:
summary:
created: 2026-09-23T16:22:52+08:00
modified: 2026-09-24T16:44:21+08:00
QA:
---
# summary

> [!summary]
> `= this.summary`

# 引用

一共有四组寄存器:

* [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=3937&selection=5,69,7,15&color=important|📖 IA32_VMX_PINBASED_CTLS, IA32_VMX_TRUE_PINBASED_CTLS]]
* [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=3938&selection=5,68,7,21&color=important|📖 IA32_VMX_PROCBASED_CTLS, IA32_VMX_TRUE_PROCBASED_CTLS]]
* [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=3940&selection=5,48,6,74&color=important|📖 IA32_VMX_PROC- BASED_CTLS2]]
* [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=3940&selection=14,49,15,74&color=important|📖 IA32_VMX_PROC- BASED_CTLS3]]

我们先说下这些寄存器怎么用:

`MSR`是`64-bit`， 将其分为高32bit和 低 32 bit:

* bit $[0,31]$: allowed 0 setting
* bit $[32,63]$: allowed 1 setting

简单来说，
* bit $[0,31]$ 用来给软件探测，哪些字段可以设置成0，也就是哪些字段(feature)可以关闭。
* bit $[31, 63]$ 用来给软件探测，哪些字段可以设置成1，也就是哪些字段（feature) 可以打开。

> [!summary] 所以这两个字段用于报告, 必需开启 / 不能打开 的控制信息。

而还有两个`IA32_VMX_TRUE_XXX_CTRLS` 寄存器，这些寄存器是什么用呢?

以`IA32_VMX_PINBASED_CTLS`为例，`IA32_VMX_PINBASED_CTLS` 只能报告 [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=4473&selection=87,0,92,43&color=important|📖 MOST of the pin-based VM-execution controls]] , 也就是不能反映所有位的状态，例如 [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=4474&selection=5,65,6,22&color=important|📖 bit 1,2,4 倍划定到了 default1 class]], 也就是说, bit $[1,2,4]$ 在该寄存器中永远被设置为1（报告了这些字段不能设置为0），但是硬件上却允许设置为0。

这本身是该寄存器的缺陷，我个人认为算是硬件BUG。那为了兼容老的，有问题的CPU，intel 定义了这些寄存器就是有这个问题（即便是在新的cpu上面也可能存在这个缺陷）。那怎么判断上面所述的 bit $[1,2,4]$ 究竟能不能设置为0呢？

通过 `IA32_VMX_TRUE_PINBASED_CTLS` 判断，手册中描述: [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=4474&selection=25,49,30,39&color=important|📖The IA32_VMX_TRUE_PINBASED_CTLS MSR (index 48DH) reports on the allowed settings of    ALL   of the pin-based VM-execution control]]

> [!notion] 所以一个是all，一个是amost，一个是真(TRUE)，一个是假，该用哪个，就不用我多说了吧。

但是，`IA32_VMX_TRUE_XXX_CTLS`  也只是在较新的CPU上才有，通过 `IA32_VMX_BASIC` bit 55判断，另外，

> [!faq] `IA32_VMX_PROCBASED_CTLS2`, `IA32_VMX_PROCBASED_CTLS3` 为什么没有这个问题 ? 
> > [!notion] 我们来思考下， 这些寄存器有必需为0 的可能性么？
> >
> > 这两个字段 用于枚举 `secondary processor-based VM-Execution controls` 或者 `Tertiary Processor-Based VM-Execution controls`
> > 这两个区域本身受:
> > * `Primary processor-based.{activate secondary controls}`
> > * `Primary processor-based.{activate tertiary controls}`
> > 字段控制，只有这两个字段为1时，`secondary，tertiary` 区域才有意义。
> > 
> > **所以 本质上, 这些字段都可以设置为0，所以没有必需为0 的这种说法。**

# related

## 可提炼的永久笔记
- [ ]
## 其他引用笔记

# TODO