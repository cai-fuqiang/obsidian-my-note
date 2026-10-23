---
type: literature
status: reading
category:
summary:
created: 2026-09-24T09:55:59+08:00
modified: 2026-09-30T15:05:02+08:00
QA:
---

# summary

> [!summary]
> `= this.summary`

# 引用

> [!PDF|] [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=4100&selection=19,0,26,11|📖 intel sdm 中关于vmcall的伪代码]]
> >```
> > IF not in VMX operation 
> >    THEN #UD; 
> >  ELSIF in VMX non-root operation 
> >    THEN VM exit;
> >  ELSIF (RFLAGS.VM = 1) or (IA32_EFER.LMA = 1 and CS.L = 0)
> >    THEN #UD;
> >  ELSIF CPL > 0
> >   THEN #GP(0)
> >```
> 

* 没有开启 `VMX operation`, 则直接报 `#UD`
* **如果在 `VMX non-root operation`, ==无条件==的 `VM exit`**
* 后面的分支是 `VMX root operation`, 有很多的判断条件，其中一个是只能在 `CPL == 0`的时候，调用，否则报`#GP`
# related

## 可提炼的永久笔记
- [ ]
## 其他引用笔记

# TODO