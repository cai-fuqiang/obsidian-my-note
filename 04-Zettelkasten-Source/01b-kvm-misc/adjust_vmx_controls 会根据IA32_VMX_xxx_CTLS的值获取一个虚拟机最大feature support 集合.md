---
type: literature
status: reading
category:
summary:
created: 2026-09-23T17:27:13+08:00
modified: 2026-09-23T17:36:15+08:00
QA:
---
# summary

> [!summary]
> `= this.summary`

# 引用

`adjust_vmx_controls` 代码展开:

```cpp
static int adjust_vmx_controls(u32 ctl_min, u32 ctl_opt, u32 msr, u32 *result)
{
	u32 vmx_msr_low, vmx_msr_high;
	u32 ctl = ctl_min | ctl_opt;

	rdmsr(msr, vmx_msr_low, vmx_msr_high);

	//high 表示可以为1的，与操作后，把不能为1 的都T走
	ctl &= vmx_msr_high; /* bit == 0 in high word ==> must be zero */
	//low 表示可以为0的，或操作后，把不能为0（必需为1) 的都加上
	ctl |= vmx_msr_low;  /* bit == 1 in low word  ==> must be one  */

	/* Ensure minimum (required) set of control bits are supported. */
	//判断 ctl_min 是否都被加上了
	if (ctl_min & ~ctl)
		return -EIO;

	*result = ctl;
	return 0;
}
```
* 参数介绍
	* `ctl_min` : 软件请求的 必需支持的feature
	* `ctl_opt` : 软件请求的 可选的支持项
	* `msr`:  指示用哪个`IA32_VMX_xxx_CTLS` 寄存器来获取信息
	* `result`: 最终调整后的 ctl的值
* 返回值:
	* 0: 所有的`ctl_min` 均满足
	* -EIO: 部分 `ctl_min` bit 没有满足
# related
* [[软件需要用类似于IA32_VMX_xxx_CTLS 寄存器来探测 VM-execution fields哪些允许使能]]
## 可提炼的永久笔记
- [ ]
## 其他引用笔记

# TODO