---
created: 2026-09-18T19:55:25+08:00
modified: 2026-09-21T15:09:44+08:00
share_link: https://share.note.sx/062947l2#KfB2Sm1vnyhX3tx5ApSGnA
share_updated: 2026-09-21T15:07:33+08:00
---
# background
$JANUS$ 仍然是在安全容器使用云底座背景下，为解决嵌套虚拟化性能而诞生的。其主要是为了降低 $PVM$ 因影子页表而带来的针对某些场景的性能损耗。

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
> 即使用$PVM$ 的在 $L1$ 以半虚拟化的方式，处理 VM(L2)和hypervisor 之间的world switch。又能让 $L0$ 以$GPT$+$EPT_{0\to2}$ 管理 $EPT$ 页表。通过协同 `L0`, `L1` 让其个私其职达到较高的性能。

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

更关键的是，$JANUS$ world switch 仍然采用  $PVM$ 方案，这也就意味着其避免了 L1 再处理 L2 事件时频繁trap L0(例如在处理 $EPT_{0 \to 2}$ violation, 仅需要trap 一次 L0, 即上面图中的`hypercall`)。

那我们来看下在 $PVM$ 实现该方案有哪些挑战。

## 挑战

### switcher MAP

$PVM$ 实现 `world switch` 的关键保证之一，是 **`switcher` 在 L1, L2 中有相同的虚拟地址**。即对于switcher而言:

$$
GVA_{L2} = GVA_{L1} \to GPA_{L1} \to HPA_{L0}
$$
在原本的 $PVM$设计方案中，Guest CR3 分为 `user_cr3`和 `kernel_cr3` 分别用于L2 运行与 L2 kernel 和 L2 user。而这两个CR3 指向的页表中，被 PVM 硬填充了 `switcher` 的映射。 从而让 L2 可以使用和 L1 相同的虚拟地址访问 $GPA_{{L1}{Switcher}}$。另外, $L1$, $L2$ 共享二段映射 $GPA_{L1} \to HPA_{L0}$, 即 $EPT_{0\to1}$，所以 $L1$ 仅处理好SPT就行。

而我们思考下:

$JANUS$ 仍然需要通过`switcher`来完成:
* world switch in $L1 \Leftrightarrow L2$
* L2 $ring_{x}$ switch: $L2_{ring0} \Leftrightarrow L2_{ring3}$

所以仍然需要switcher 满足:

$$
GVA_{L2} = GVA_{L1} \to GPA_{L1} \to HPA_{L0}
$$

而 `switcher` 本身位于 $L1$  kernel，属于 $L1$ 的代码，$L2$ 无感，不能修改（甚至不可见)，也这也就意味着:

**$L2 \ CR3$ 加载的 $PGD$ 中关于 switcher 部分，仍然需要由 $L1$ 直接管理。并且要做到 $L2$ 篡改修改switcher的内容**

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

这些事件导致相比于PVM来说，带来了额外的开销。而 `JANSUS` 则利用 intel 架构的一些新feature 避免了一些world switch。

### Track Guest Page Access
某些场景需要hypervisor track Guest page access, 例如热迁移，其要利用 `WP` track guest write operation。而无论是在`PVM` 还是在嵌套虚拟化，`L1` 都能直接通过 $SPT$ or $EPT_{1 \to 2}$ 捕捉到Guest 行为。

而 `JANUS` 不同，`L1` 不再维护任何中间页表。这也就意味着, `L1` 不再能通过页表来track Guest 行为。而这些信息 $L0$ 可以通过 $EPT_{0\to2}$ 获取，这时需要 $L0 \Leftrightarrow L1$ 相互协作， $L0$ 将这些信息传递给 $L1$。

## 实现细节

我们来看下 `JANUS` 是如何解决/规避上述挑战的。
### use shadow root page to fix switcher mapping

如何强制 $L2$ 在 $VA$ 中增加对 `switcher` 的映射，并且不能自行篡改(这个需求 `PVM` 同样也有)。最有效的方法仍然是通过`shadow page`。从`PVM`的实现中，我们知道，PVM 将 L2 的 kernel 虚拟地址空间，挤压到了一个 `PUD range`, 所以，以该粒度来看，可以只影子 $PGD$ 即可。

于是, $JANUS$ 在 load $CR3$ 时，会构造 `shadow root pagetable`, 将 $L2 \ CR3$ 加载 `shadow root pagetable`, 并在该pagetable中，塞入 switcher的映射。当 $L2$ 要修改 $PGD$, 则需要调用 `hypercall` 通知 $L1$ 同步, $L1$ 会检查$L2 \ PGD$ 是否修改了 $switcher \ VA \ range$。

***

**但是，事情远没有那么简单。除 $PGD$ 以外的$GPT_{L2}$均不被track，这意味着，$L2$ 可以将 $GPA_{switcher}$ 作为 $GFN$ 或者是中间页表。从而修改这些页表。而一旦 $EPT_{0 \to 2}$ 中建立了 $GPA_{switcher}$ 映射，$L2$ 构造的这些非法映射，将不再被 $L0 \ L1$ 捕获。更为关键的是，$EPT$ 没有`U/S access right` 控制字段，也就无法通过 $EPT_{0 \to 2}$ 限制 处于$ring_3$中的 $L2$ 对 $L1$ switcher 的访问**。

> [!faq]  怎么解决呢?
> 目前最好的解决方法是: 无法完全避免 $L2$ 对 switcher的访问，但是可以通过 $EPT_{0 \to 2}$ 中的 $writeable$ 字段限制 $L2$ 对 switcher的写动作。

![[osdi2026-janus-paper.pdf#page=9&rect=48,582,306,728|osdi2026-janus-paper, p.9]]

上图中, $PUD_{L1}$ 表示 $GVA_{switcher}$ 的 虚拟地址映射区间，而 $PUD_{L2}$ 表示 $GVA_{L2}$ 的地址空间，在 L2 的物理地址空间中，shadow root, switcher, switcher 相关的页表，属于L1 管理的内存。但是这些page, 将被映射进 $EPT_{0\to2}$ 供 Guest real $PGD$, 以及 switcher 的 物理页，以及访问switcher 物理页所需的 $GPT$ 使用。**这些page 为了防止被 $L2$ 篡改，在 $EPT_{0 \to 2}$ 中被设置为 $RO$**。

此外，还有一个重要的问题: 在 $PVM$ 中, $L2$ $GVA_{switcher}$, 确保自己分配的 $GVA$ 不能覆盖和 switcher 重叠。而在PA的管理方面，$PVM$ 和 $JANUS$ 不同，$PVM$ 通过影子页表，可以让 非switcher 的 $GVA_{L2}$ 通过其管理的 $SPT$ 映射到 $L1$ 期望的 $GPA_{L2}$。  而$JANUS$ 不同，由于 $GPT_{L2}$ 由$L2$ 自己管理，$GFN$的分配完全由$L2$ 控制，所以 $L2$ 还需要关心 $GPA_{switcher}$, 从而避免 $L2$ 分配的 $GPA$ 和 $L1$ 重叠。所以和 $PVM$的 VA 地址空间协议一样，$JANUS$ 同样需要一个协议，来规范 $L2$ 所使用的物理地址范围。

于是,  $JANUS$ 规定，$L2$ 使用 $GPA$ 必须带 $V$ bit(bit 44) 。这也就意味着，整个地址空间被分成了两半，带$V$ bit 的高地址空间，分配 $L2$ , 不带 $V$ bit 的低地址空间分配给 $L1$ 使用。如下图所示:

![[osdi2026-janus-paper.pdf#page=9&rect=311,616,567,736|osdi2026-janus-paper, p.9]]
### use VMFUNC && VE to reduce trap to L0

每当 $L1 \Leftrightarrow L2$ 进行world switch 时，都要切换 $EPT_{ _{0\to1} \Leftrightarrow _{0\to 2}}$。而为了避免在该过程中trap L0, 可以使用 Intel 较新的VMX hardware feature: 
```
VMFUNC switching EPTP
```

简单来说，可以通过在 $L2$ 中执行 $VMFUNC$ 指令，从而在 VMX non-root operation 下切换 EPTP。

***

在 $JANUS$ 触发 `EPT violation`的场景，常规的操作:
![[Excalidraw/NOT USE VE VS USE VE IN JANUS.excalidraw.md#^group=fFBpr7Su|60%]]

其中, 步骤 1️⃣ trap到 `L0`时，由于 `L0` 没有 {$GPA_{L2} \to GPA_{L1}$} 的映射关系，所以其只能再次将这个事件传递给$L1$(步骤2), $L1$ 将这个信息告诉$L0$ 后，$L0$ 才能构建 $EPT_{0\to2}$。

> [!faq] 能否将这个事件直接注入 $L1$ 呢
>
可以使用 `VE` feature, 让 `EPT violation` 直接 通过 `#VE` 异常注入 $L1$（如下图所示的步骤 1️⃣)

![[osdi2026-janus-paper.pdf#page=10&rect=44,563,296,737]]

> [!danger] 但是让 $L1$ 接管全部的 `EPT violation` 也有问题
> 例如 在使用 $EPT_{0 \to 2}$ 的时候, 访问switcher。这时将会注入 `#VE` , 而如果 `#VE, #PF` 等 Vector handler 相关的switcher 也没有映射，将直接产生 `tripple fault`。
> 为此，而所有的 $EPT_{0 \to 2}$ 的映射关系的建立，都应该由 $L1$ 经过hypercall 发起，所以最直接的办法是:
> * 将 swithcer 部分的`EPT violation` 先由 $L0$ 接管
> * 再将 $EPTP$ 切换 $EPT_{0 \to 1}$
> * 将 `#VE` 注入到 $L1$
>
> 怎么控制 在使用 $EPT_{0 \to 2}$ 时，选择性的 将 访问 $GPA_{switcher}$ 触发的 `EPT Violation` 由 $L0$接管，而其他的 $GPA_{L2}$, 通过 `#VE` 直接注入 `L2` 呢?
> > $EPT$ 支持设置其 63 bit -- `Suppress #VE`, 让 某些地址的访问，直接trap 到 $L0$
> 
> > [!failure] 另外还有个问题，`PVM` 在运行 switcher时，存在一个 `uninterruptable context`, 该上下文不允许被外部事件打断。而 $L0$ 注入 `#VE`， 也应该遵守这个原则。

### Track Guest Page Access

> [!todo]
> 这块我没有仔细看论文，先略过这部分。

# $JANUS$ 性能评估
## real world application

$JANUS$ 论文提到, 其在 _leading cloud provider's PaaS platform_(是谁，好难猜啊，不会是阿里云吧)发布了:
* Flink distributed stream
* batch processing system

其对比了 $PVM$，$JANUS$, $RUNC$ (这里的$RUNC$ 我不确定是裸金属，还是 $L1$ )，其中:

> [!fail] PVM 在 C++引擎的 `flink` 查询上比 `RUNC` 容器增加了 30%, 而在 JAVA 引擎上，增加了 20%

> [!success] 而 $JANUS$ 对比 `RUNC` 则增加了 不到 5% 的损耗。（这个损耗是相当的低, 感觉他们 $L1$ 的优化也是比较彻底的)

## Memory-Intensive Applications

作者测试了:
* ebizzy
* UnixBench execl and shell
* Kbuild
* SPECjbb
* Dedup
* In-Memory Analytics and Graph Analytics from the CloudSuite
* stress-ng 访问冷热内存(这个单独放到一个图中)

这些测试覆盖了大部分的内存使用场景,包括:
* random memory initialization
* frequent modification
* high-intensity data access.

结果如下，可以看到 `Kata-JANUS` 在很多场景下，表现的十分优秀
![[osdi2026-janus-paper.pdf#page=12&rect=51,481,552,720|osdi2026-janus-paper, p.12]]

另外，在`stress-ng` 访问冷热内存是，`Kata-JANUS`也表现出非常强悍的性能:

![[osdi2026-janus-paper.pdf#page=13&rect=43,595,302,731|osdi2026-janus-paper, p.13]]

其在冷内存上，性能接近 $PVM$($PVM$的优势区)，其在热内存上，性能接近 $KVM$($KVM$ 的优势区)。

## In-memory Key-Value Stores

内存延迟敏感程序测试如下:

![[osdi2026-janus-paper.pdf#page=13&rect=315,566,561,735|osdi2026-janus-paper, p.13]]

从上图可以看到, `Kata-JANUS` 性能处于最优。

> [!attention] 这里$PVM$ 竟然, 性能比 $KVM$ 高，和我测试的结果不同，可能还是测试命令方式不同？

## Micro-benchmarks

### world switch

![[osdi2026-janus-paper.pdf#page=13&rect=348,250,526,317|osdi2026-janus-paper, p.13]]

$JANUS$ 因为world switch需要做一些额外动作，例如 `VMCALL` 所以其性能比 $PVM$ 略低(差别非常小）。但是比 $KVM$ 性能高很多。

![[osdi2026-janus-paper.pdf#page=14&rect=59,393,286,465|osdi2026-janus-paper, p.14]]

> [!todo] 该图应该想表达在建立冷内存映射所消耗的时间, 但是部分数据我没有看懂
> 
> 例如: `GPT fault(Fix GPT)` 分别代表什么时间，论文中并没有解释清楚。

简单解释下 `GPT fault` 应该指的是,   在 $L2$ 中修复 页表的时间（ $PVM$ 耗时较长可能因为，Page fault 次数多导致), 而 EPT/SPT fault 则是指 为修复 EPT/SPT $L1$, $L0$ 所消耗的时间总和，这样两者的时间和就是总时间。(另外上图还是更偏向冷内存, 因为PVM GPT fault 的时间还是不够长)

从上面结果看, `Kata-KVM` 在 `GPT fault` 有很大的优势，得益于其可以在 $L2$ 中直接处理 `#PF`, 而 $PVM$, $JANUS$ ，还需要靠 `switcher`做中转。(但是 `switcher`本身的损耗有这么大么...)。另外 $JANUS$ 在 EPT fault，处理部分，由于有效减少了world switch次数，从而让 EPT fault 处理时间下降了一半左右。（另外，`Kata-JANUS(#VE)` 比 `Kata-JANUS` 减少了一次 world switch，性能提升了1000 cycles, 而 $KVM$ 比 $JANUS$损耗提升了20000多，可见，其损耗不仅仅是world switch次数导致，可能还有 $L0$ , $L1$  对 `VMX` feature的 模拟导致的代码路径过长原因。(个人猜测)


# 结论

$JANUS$ 通过协调 $L0, L1$，让 $L0$, $L1$ 各自负责其擅长的领域，在 $PVM$ 基础上，避免了 影子页表的缺点，并且利用各种硬件特定，减少 实现 $JANUS$ 所带来的不必需的world switch, 从而**在==不同类型的负载上==达到了==非常好==的性能**。

# 参考链接
1. [JANUS: Cross-World, Cooperative Nested Virtualization for Secure Containers](https://www.usenix.org/conference/osdi26/presentation/lai)
2. [Re: [RFC PATCH 00/73] KVM: x86/PVM: Introduce a new hypervisor](https://lore.kernel.org/all/Zd4bhQPwZDvyrF44@google.com/#r)
3. [PVM ISSUE: some questions about PVM PF performance](https://github.com/virt-pvm/linux/issues/27)
