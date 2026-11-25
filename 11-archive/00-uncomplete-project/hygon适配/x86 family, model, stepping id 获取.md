---
share_link: https://share.note.sx/60mo1ai8#QhfUBVIrFoPupPOZxbnDDg
share_updated: 2026-10-27T15:17:03+08:00
---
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


# 参考链接
* [海光 C86 全系列 CPU 参数表](http://www.pzz.cn/?id=36)