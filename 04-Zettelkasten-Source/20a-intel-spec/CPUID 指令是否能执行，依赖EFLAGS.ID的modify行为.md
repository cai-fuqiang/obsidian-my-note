---
type: literature
status: processed
category: intel_spec
summary: EFLAGS.ID如果能被软件修改，则表示可以执行CPUID指令
QA:
---
# summary

> [!summary]
> `= this.summary`

# 引用

[[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=3054&selection=46,0,49,26|📖 EFLAGS.ID(bit21)可以被软件通过set/clear（翻转）来探测是否支持CPUID 指令]]

`INTEL SDM`在 CPUID指令章节是如下描述的:

> [!PDF|] [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=803&selection=10,0,12,53|📖 intel sdm CPUID section 关于 EFLAGS.ID 描述]]
> > The ID flag (bit 21) in the EFLAGS register indicates support for the CPUID instruction. If a software procedure can set and clear this flag, the processor executing the procedure supports the CPUID instruction. This instruction operates the same in non-64-bit modes and 64-bit mode

大致意思是，如果软件能够修改 `EFLAGS.ID`, 则表示处理器可以支持`CPUID`指令。

> [!notion] 
> 由于古老的CPU 不支持CPUID指令，所以需要一种方式来探测CPUID指令feat。但是一般都使用CPUID指令来探测CPU feature。所以这变成了一个先有鸡还是先有蛋的问题。而INTEL 工程师的解决逻辑是，通过另一条指令来实现CPUID feature 探测。（modify EFLAGS.ID)

# related
* [[探测CPUID指令是否可用|Linux kernel代码中关于探测cpuid指令是否可用]]
## 可提炼的永久笔记
- [ ]
## 其他引用笔记

# TODO