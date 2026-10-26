---
created: 2026-09-30T13:23:51+08:00
modified: 2026-10-26T10:06:45+08:00
---
# 内核编译Makefile
* `arch/x86/boot/Makefile`
```
$(obj)/bzImage: $(obj)/setup.bin $(obj)/vmlinux.bin $(obj)/tools/build FORCE
	$(call if_changed,image)
	@$(kecho) 'Kernel: $@ is ready' ' (#'$(or $(KBUILD_BUILD_VERSION),`cat .version`)')'
```

# startup_32 函数

该代码运行`32-bit mode` 下，主要的职责是，准备进入long mode 所需要的条件, 并进入long mode.

## startup_32 part1
```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "82-91"
TITLE: "startup_32 part1"
FONT_SIZE: 12
COMMENTS:
```

`startup_32`  必须是0， 这个是 和`bootloader`约定的 `ABI`

具体保证见附录 [[Linux boot#A.1 保证`startup_32` 位于偏移0|A1]]

> [!missing] 此时已经进入保护模式，但是还未开启分页。具体可以看`setup.bin` 跳转`startup_32`。另外，进入`lmode`, 需要满足以下条件:
> *
> #TODO
## startup_32 part2

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "93-104"
TITLE: "startup_32 part2"
FONT_SIZE: 12
COMMENTS:
```

`call 1f` 该指令的下一条指令地址压入堆栈(**注意，这里就是下一条指令的==绝对地址==，而不是相对偏移**),  并跳转到`1f` 处，而随后 `popl %ebp` 将栈中压入的 `%ebp` 取出,  而`rva(1b)` 则是获取 `1b` 位于 `startup_32` 的偏移，而 ebp减去这个偏移后，则得到了 `startup_32` 加载的实际物理地址，即:

$$
\begin{align}
ebp &= line\_103_{phys\_addr} \\
offset_{line103\_startup32} &= (line\_103_{symbol\_addr} - startup\_32_{symbol\_addr}) \\
&= $rva(1b) \\
offset_{line103\_startup32} &= (line\_103_{phys\_addr} - startup\_32_{phys\_addr}) \\
startup\_32_{phys\_addr} &= line\_103_{phys\_addr} - $rva(1b)
\end{align}
$$

> [!summary] 104行就是公式的最后一行

***

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "106-109"
TITLE: "startup_32 part3"
FONT_SIZE: 12
COMMENTS:
```

107行，获取`gdt`的物理地址到 `RAX`, 并调用`lgdt` 加载 `gdt`(32-bit), 详细细节见 [[Linux boot#A.2 gdt符号展开|A2]], 此时 `eax`的值，指向`gdt`

***
```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "111-126"
TITLE: "startup_32 part3"
FONT_SIZE: 12
COMMENTS:
```

* `112-117` 赋值段寄存器。(不包括段寄存器)
* `120` 弄一个临时栈
* **`CS` 段寄存器 只能==通过长跳转==更改**, 所以`125` 行通过`lretl`长跳转 126行

***
`126-146`代码不展开, 主要工作:
* sev特殊处理
* 判断是否能进入long mode, 如果不能，跳转 `Lno_longmode`
* 以及 `kernel relocate` 的一些操作(kaslr)

***
```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "147-162"
TITLE: "startup_32 part4"
FONT_SIZE: 12
COMMENTS:
```

 这段代码主要是处理 `relocate`:

***

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "164-197"
TITLE: "startup_32 part2"
FONT_SIZE: 12
COMMENTS:
```
1. `line 168-171` 使能PAE
2.  `line 183` 行, 调用`get_sev_encryption_bit()` 获取加密位。`eax`为返回值, 并在`line 188`行，将掩码存放到`edx`中, 同时将 `sev_status` 变量设置为1。注释中提到这里只需要设置`MSR_AMD64_SEV_ENABLED_BIT(0 bit)`，预示着早期的页表已经使用`c-bit` 。
# 附录

## A.1 保证`startup_32` 位于偏移0
首先看 `startup_32`位于的section:

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "25-26,55,82-83,282-286"
TITLE: "startup_32"
FONT_SIZE: 12
COMMENTS:
```

而__HEAD的定义为:
```
#define __HEAD		.section	".head.text","ax"
```

> [!note] 在`compressed` 目录，仅有这一个地方用了`__HEAD`, 而`startup_32` 后面的符号是 `startup_64`, 其被编译到了 `0x200`的位置。
> 所以，`startup_32` 位于`.head.text`的开始位置。

查看链接脚本:
```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/vmlinux.lds.S"
LINES: "19-29"
TITLE: "vmlinux.lds.S"
FONT_SIZE: 12
COMMENTS:
```

**链接脚本将section `head.text`==链接到了 0 地址==**

## A.2 gdt符号展开

```embed-cpp
PATH: "https://raw.githubusercontent.com/cai-fuqiang/linux-stable/pvm-612/arch/x86/boot/compressed/head_64.S"
LINES: "600-615"
TITLE: "gdt"
FONT_SIZE: 12
COMMENTS:
```


> [!bug] 手册中并未描述 `lgdt` 内存操作数，以及base addr 指向的 gdt 条目地址需要8-byte align.（可能处于性能考虑?) 待测试

gdt 符号(32-bit) 包括下面几部分

| name        | size(byte) | offset | 代码行     |
| ----------- | ---------- | ------ | ------- |
| limit(size) | 2          | 0      | 607     |
| base_addr   | 4          | 2      | 608     |
| entry       | $n * 8$    | 0      | 607-614 |
| entry1      | 8          | 0      | 607-609 |

`gdt64(64-bit)`包括下面几个部分:

| name        | size(byte) | offset | 代码行     |
| ----------- | ---------- | ------ | ------- |
| limit(size) | 2          | 0      | 602     |
| base_addr   | 8          | 2      | 603     |
| entry       | $n * 8$    | 16     | 607-614 |
| entry1      | 8          | 16     | 607-609 |

`lgdt` 指令要求在32-bit mode 下， 目的操作数指向一个 6byte 数据地址，而在 64-bit mode 下，目的操作数指向一个 8-byte 数据地址。

> [!faq] 为什么`gdt64` 和 `gdt` 可以共享同一个格式的部分gdt条目呢? 
> 因为数据段和代码段描述符(非 system descriptor) 大小为8-byte，只有`system descriptor` 才被扩展`为64-bit`

> [!danger] 内核中没有使用 `index = 0` 的 GDT descriptor, 但是看样子也填充了，有没有什么副作用