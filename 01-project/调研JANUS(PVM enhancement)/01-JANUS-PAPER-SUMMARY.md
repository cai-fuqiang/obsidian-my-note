---
created: 2026-09-18T19:55:25+08:00
modified: 2026-09-20T18:31:37+08:00
---
# background
JANUS仍然是在安全容器使用云底座背景下，为解决嵌套虚拟化性能而诞生的。其主要是为了降低`PVM`因影子页表而带来的针对某些场景的性能损耗。

具体来说，目前有两种内存虚拟化的实现:

![[JANUS文献笔记汇总#^db6eb9]]

两种嵌套内存虚拟化的实现各有优劣:

| 实现方式                | 代表者     | 优点                                                     | 缺点                                    | 适合场景         |
| ------------------- | ------- | ------------------------------------------------------ | ------------------------------------- | ------------ |
| SPT+$EPT_{0 \to 1}$ | PVM     | $EPT_{0\to1}$ 在 L1 预热后，不在变更，SPT 可以直接在L1中处理。修复 SPT 代价更低 | SPT所代表的映射是 GVA->$GPA_{L1}$, 其映射关系经常变动 | 冷内存场景，例如内核启动 |
| GPT+$EPT_{0 \to 2}$ | NEST VM | fix GPT不需要trap L1 or L0, 而 EPT 映射关系固定, 在内存预热后性能能接近裸金属  | 建立 $EPT_{0\to2}$页表需要L0参与，代价更高         | 热内存场景        |
如下:
![[JANUS文献笔记汇总#^ea569b]]

另外, 这也反映了两种虚拟化在不同的主导方所产生的优势不同:

| 虚拟化方式    | 主导方 | 优点                          |
| -------- | --- | --------------------------- |
| PVM      | L1  | world switch fast           |
| NEST KVM | L0  | EPT02 create a STABLE map.. |
也就是说，由L1 主导的`PVM`, 由于其event handle bypassL0直接trap L1，更适合处理world switch。
由L0 主导的 `NEST KVM`，更适合建立较稳定的映射，从而减少 因映射改变而造成`#PF`。

> [!notion] 能不能将两者结合？
> 即使用`PVM` 的在 `L1` 以半虚拟化的方式，处理 VM(L2)和hypervisor 之间的world switch。又能让 `L0` 以`GPT+EPT02` 管理`EPT`页表。通过协同 `L0`, `L1` 让其个私其职达到较高的性能。

***
蚂蚁在今年 2026 USENIX 发布 `JANUS`,  其`JANUS` 是一种**高性能的==嵌套虚拟化==** 框架，实现了L0, L1之间的密切合作，将CPU 分配给L1主导，内存虚拟化分配给L0主导。

> [!quote] 早在 链接<sup>2</sup> 中，Sean 提到了 蚂蚁有计划在L0做一些优化，并提出了在L0, L1之间半虚拟化实现内存嵌套虚拟化的构想
> 
>> It doesn't seem like avoiding L0 changes was the driving decision, since IIUC
you have plans to make changes there as well.
>> ...
>> If we're willing to define a fully PV interface between L0 and L1 hypervisors, I
suspect we provide performance far, far better than nVMX/nSVM.  E.g. if L0 provides
a hypercall to map an L2=>L1 GPA, then L0 doesn't need to shadow L1 TDP, and L1
doesn't even need to maintain hardware-defined page tables, it can use whatever
software-defined data structure best fits it needs.

# JANUS 方案细节

## JANUS overflow

`JANUS` 基于 `PVM` 开发，在 CPU 虚拟化方面，仍然采用 PVM 半虚拟化方式，通过`switcher` 实现`world switch`。
![[osdi2026-janus-paper.pdf#page=8&rect=52,562,284,735|osdi2026-janus-paper, p.8]]
从上图可以直观看到
* L1 除了通过 `Switcher` 处理 L2 的 `VM-exit`
* $VMCS_{0\to1}$  中的 $CR3$ 直接加载 $GPT_{L2}$, 变更 $GPT_{L2}$, 不再trap $L1$ !
* L1 中不构建 `secondary page table`, 在 L0, L1 之间通过 PV 接口 -- `Map()`, `Unmap()`, 直接让 L0 构建 $EPT_{0->2}$。当切换L2时，切换 $VMCS_{0->1}$ 中的 EPTP 为 $EPT_{0->2}$

好，该方案对比原来的`PVM`方案，最大的提升是 L1 不再track $GPT_{L2}$ , 这也就意味着变更 $GPT_{L2}$ 将Bypass L1, 所以 `#PF` 可以直接由 L2处理(其是并没有完全bypas, 只有$PGD$ 需要 L1 简单处理)。这不就是 EPT-on-EPT的内存虚拟化的优势么?

更关键的是，`JANUS` world switch 仍然采用  `PVM`方案，这也就意味着其避免了 L1 再处理 L2 事件时频繁trap L0(例如在处理 $EPT_{0 \to 2}$ violation, 仅需要trap 一次 L0, 即上面图中的`hypercall`)。

那我们来看下在`PVM`实现该方案有哪些挑战。

## 挑战

### switcher MAP

`PVM` 实现 `world switch` 的关键保证之一，是 **`switcher` 在 L1, L2 中有相同的虚拟地址**。即对于switcher而言:

$$
GVA_{L2} = GVA_{L1} \to GPA_{L1} \to HPA_{L0}
$$
在原本的 `PVM`设计方案中，Guest CR3 分为 `user_cr3`和 `kernel_cr3` 分别用于L2 运行与 L2 kernel 和 L2 user。而这两个CR3 指向的页表中，被 PVM 硬填充了 `switcher` 的映射。 从而让 L2 可以使用和 L1 相同的虚拟地址访问 $GPA_{{L1}{Switcher}}$。另外, L1, L2 共享二段映射 $GPA_{L1} \to HPA_{L0}$, 即 $EPT_{0\to1}$，所以 $L1$ 仅处理好SPT就行。

而我们思考下:

`JANUS` 仍然需要通过`switcher`来完成:
* world switch in $L1 \Leftrightarrow L2$
* L2 ring_x switch $L2_{ring0} \Leftrightarrow L2_{ring3}$

所以仍然需要switcher 满足:

$$
GVA_{L2} = GVA_{L1} \to GPA_{L1} \to HPA_{L0}
$$

而 `switcher` 本身位于 `L1` kernel，属于L1 的代码，L2 无感，不能修改（甚至不可见)，也这也就意味着:

***$L2 \ CR3$ 加载的 $PGD$ 中关于 switcher 部分，仍然需要由L1 直接管理。并且要做到L2篡改修改switcher的内容**

而在 `JANUS`中，出现了下面的变化:

* $L1$ 不再 track $GPT_{L2}$ , $L2$ 可以自行修改 $GPT_{L2}$, $L1$ 无法感知
* $L1$, $L2$ 不在共享二段映射, 意味着每个L2 都有自己的 $EPT_{0\to2}$, 并且不能直接共享 $EPT_{0\to1}$

而也就意味着:
* $L2$ 可以自行建立到 $L0$的映射，并篡改
* $L2$ 可以更改 $switcher$ 映射，以至触发 `tripple fault`
* 每个 $EPT_{0\to2}$ 都要建立到switcher的映射，如果`switcher` 特别大，并且 L0 倾向于预分配的话，将带来不小的内存消耗。
### avoid trap to L2

`JANUS` 增加了 $L0, L1$ 的协作，这也就意味着，有一些事件可能要$trap \ L0$ 处理, 例如:
* $EPT_{0 \to 2}$ violation
* $L1, L2$ world switch to modify $VMCS_{02}$ EPTP
# 参考链接
1. [JANUS: Cross-World, Cooperative Nested Virtualization for Secure Containers](https://www.usenix.org/conference/osdi26/presentation/lai)
2. [Re: [RFC PATCH 00/73] KVM: x86/PVM: Introduce a new hypervisor](https://lore.kernel.org/all/Zd4bhQPwZDvyrF44@google.com/#r)
