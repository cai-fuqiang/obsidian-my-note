---
type: literature
status: processed
category: kernel boot
summary: "`have_cpuid_p()`函数用来probe CPUID指令是否可用"
created: 2026-10-26T16:38:07+08:00
modified: 2026-09-04T13:33:33+08:00
QA:
---
# summary

> [!summary]
> `= this.summary`

# 引用

`have_cpuid_p()`用来探测`cpuid`指令是否可用:
```cpp
/* Probe for the CPUID instruction */
int have_cpuid_p(void)
{
	return flag_is_changeable_p(X86_EFLAGS_ID);
}
```

而 `flag_is_changeable_p()` 用来检测，`EFLAGS`中的 `x-bit` 是否能发生改变:

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux/v7.1-rc3/arch/x86/kernel/cpu/common.c"
LINES: "291-321"
TITLE: ""
FONT_SIZE: 12
COMMENTS:
```

代码逻辑较简单:
* 306: 保存原始值，方便后续恢复
* 307-308: EFLAGS的读取，往往是先`pushfl`，再`popl`, 所以这里是将EFLAGS的值获取到寄存器(`%0`)
* 309: 将刚获取的eflags值（作为old value 存放到`%1`中(f2))
* 310: 将 寄存器中EFLAGS中的`flag` 翻转 
* 311-312 : EFLAGS的写入，往往是先将预写入的值压栈，然后再指令 `popfl`
* 313-314: 按照老方法再次读取 `EFLAGS.ID`值（作为new value 存放到 `%0` 中 (f1))
* 315: 恢复EFLAGS原始值(和306行对应)
* 302: 比对 old value 和 new value 的 flag bit 是否不同，如果不同则返回true

# related

## 可提炼的永久笔记
- [ ]
## 其他引用笔记
* [[CPUID 指令是否能执行，依赖EFLAGS.ID的modify行为|Intel spec中关于CPUID指令探测部分]]
# TODO