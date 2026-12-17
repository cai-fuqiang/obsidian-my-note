# overflow

## tc qdisc含义

tc 全称 **Traffic Control** , 即流量控制。

==🔴q== ==🟢disc== 可以分为:
* ==🔴queueing==: 排队
* ==🟢disciplines==: 规则

所以 `tc-qdisc` 组合起来为 **用于管理和调度网络数据包的排队规则**。所以关键在于后者，如何利用排队规则，来进行流量控制。
## 队列(Queues) 和排队规则 (Queueing Disciplines)

> [!quote]  下文主要来自`[1]`, 这个地方作者写的太好了，直接copy。

**通过对数据包进行==排队（queuing）==，我们可以决定数据的==发送==方式**。这里非常 重要的一点是：我们**只能对==发送数据（transmit）进行整形==** (shape the data）。 **互联网的工作机制**决定了**接收端无法直接控制发送端的行为**。这就像你家的（实体！） 信箱一样：除非能联系到所有人（告诉他们未经同意不要寄信过来）， 否则你无法控制多少封信会飞到你的信箱里。

> [!notion] 所以，排队实际上对发送队列进行排队。

## qdisc class

qdisc可以分为:
* **classless qdisc**: 不分类排队规则
* **classful qdisc**: 分类排队规则

 而 **classless qdisc** 则是对**某个网络接口上的==所有==流量进行==无差别==整形**。“整形"包括:
 * reschedule
 * delay
 * drop
而 **classfull qdisc** 则是**一个排队规则后，==又包含其他排队规则==** ?? (其本质上是进入了另一个队列)

# classless qdisc

classless disc 最常用的是 ==🔴pfifo_fast==, 这是**很多系统上==默认的排队规则==**。

****
## pfifo_fast

**fifo** 是一个先入先出队列(First In , First Out)。
![aaa](http://linux-ip.net/articles/Traffic-Control-HOWTO/images/pfifo_fast-qdisc.png)
**pfifo_fast** 有三个band(三个队列)。**三个队列有==不同==的处理==优先级==**。
* 其中0优先级最高，而2优先级最低，优先处理0优先级的
* 内核会检查数据包中的 **TOS** 字段，将 **==最小延迟==的包放到band 0**
* 每个band 都执行FIFO 规则;

## TBF ( Token Bucket Filter)
略
## SFQ (Stochastic Fairness Queueing 随机公平排队)
略

# Classfull qdisc (分类别排队规则)

如果想对 **==不同类型==的流量做==不同处理==**。那 **classfull qdisc** 非常有用。其中一种是CBQ(Class Based Queueing, 基于类别排队),  这种类型的qdisc 使用太广泛了，导致大当家将广义上基于类别的排队等同于CBQ。但实际并非如此。

> [!note] CBQ 是 Classfull qdisc 中最古老也是最复杂的一种。 

## Classfull qdisc 相关术语

| 术语名称                      | 解释                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| classes(类别)               | 每个classful qdisc中可能会包含几个class。每个class可以直接添加qdisc，也可以添加class。<br>leaf class 是没有child class的class，这种class中 attach了一个qdisc，负责该class的数据发送。<br>所有的class，都会attach一个qdisc，默认attach fifo qdisc。当向这个class添加child class时，这个fifo qdisc 会被自动删除。这个class成了一个internal class，**internal class 没有qdisc。**                                                                                                                                                                                                                                                                                                                               |
| Classifier<br>(分类器)       | `classifier`通常指内核中分类器的模块/算法。例如<br>u32: `cls_u32`<br>fw: `cls_fw`<br>flower: `cls_flower` 按照五元组分类<br>bpf: `cls_bpf`<br>这些`classifier`只是提供一些"匹配能力"。                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Filter(过滤器)               | 每个classful qdisc通过filter判断每个包放到哪个class。<br>filter 则是挂载某个qdisc/class 作用域下的一条匹配条目。包含:<br>1. 使用哪个classifier <br>2. classifier 匹配参数<br>3. 优先级<br>4. 协议<br>5. Action：匹配后的动作<br><br>Filter 可以挂载到class，也可以挂载到qdisc<br>**挂载到classful qdisc**: 服务于整个classful qdisc的分类<br>当一个数据包到达这个classful qdisc时，qdisc会遍历挂在自己名下的所有filter链。这些filter会决定数据包应该被送到当前qdisc 管辖的哪个class。<br><br>**挂载到class 上:** 在 子层级中优先生效，服务于当前子层级的class分类<br>如果这个class为internal class，其下挂载了多个class，可以用filter将数据包过滤到某个child class<br><br>**挂载到classless qdisc**: 无分类功能，可以指定Action<br>classless qdisc不能用filter分类，但是某些classless qdisc可以用filter执行action，例如，可以将某些包根据规则丢弃 |
| scheduling                | 当网卡/上层准备好发送下一个包时，qdisc 决定从哪个队列，哪个class取哪个包发出去，这个过程叫做调度。<br><br>E.g. 前面提到的**pfifo_fast disc** 调度算法。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| shaping(整形)               | 在包发出去之前进行延迟处理。shaping一般指的是egress的行为，(ingress方向的脚 policing)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Policing(执行策略)            | 延迟/丢弃包来达到预设贷款的过程。在Linux上，policing 只能对包进行丢弃不能延迟。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Work-Conserving qdisc     | **随到随发qdisc**<br><br>只要有数据包就会立即发送。它永远不会延迟数据包发送                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| non-work-Conserving qdisc | 某些qdisc，例如TBF，可能会延迟一段时间再将一个包发送出去，以达到期望的带宽                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
## 基本处理流程

![数据包处理基本流程|900](https://developer.qcloudimg.com/http-save/yehe-admin/844e8c5a7381ee2d86aed87d8e38fed4.png)
* 最左边表示网卡收包，收包进来后，首先走到 **Ingress Qdisc** 进行处理。(这里面只能做一些丢弃的策略)
* 收包进来后，有两种包处理:
	1. 传递到协议栈，最终给应用程序
	2. 直接转发
* 而`Forwarding`的包也有两类
	1.  转发的报文
	2. 来自于用户程序的报文
  但无论如何这些包需要发出去。而发出去之前，要走 `Egress Qdisc`。

## qdisc 属性/相关概念: root,handles, siblings and parents
* 每个接口都有一个 egress "root qdisc"。默认情况下，这个root qdisc 就是前面提到的 classless 的 **pfifo_fast** qdisc.
* 每个接口可能还有一个ingress qdisc，用来对收包方向的流量执行策略;
* **每个qdisc和 class 还会分配一个==handle==**: 可以通过handle 配置 qdisc，class。

**_handle_**:
* 每个handle格式: `<major>:<minor>`
* qdisc 的handle格式为  : `x:` (对 `x:0`) 的简写
* root qdisc的major为1 (handle 为 `1:` or `1:0`)
* major number 在 一个qdisc tree中必须唯一。(egress, ingress)
* minor number 在一个qdisc/class 中必须唯一。

**_class_**
* 每个class的major number 必须与其parent一致;

### filter 如何对流量进行分类

一个典型handle层级如下:
```
                     1:   root qdisc
                      |
                     1:1    child class
                   /  |  \
                  /   |   \
                 /    |    \
                 /    |    \
              1:10  1:11  1:12   child classes
               |      |     |
               |     11:    |    leaf class
               |            |
               10:         12:   qdisc
              /   \       /   \
           10:1  10:2   12:1  12:2   leaf classes
```

> [!notion] `qdisc` 类似于一个PCI bridge，而Major 相当于`bus` number.

如果从`1:`路由到`12:0`, 经过的节点为:
```
1: -> 1:1 -> 1:12 -> 12: -> 12:1
```

整个链条中，每个节点都attach了一个filter。每个filter都会执行给出一个结果，根据这个结果判断选择哪个分支。

> [!question] 但是 `1: -> 12:2` 也是有可能的，即attach到root qdisc的filter可以决定直接将包发送给`12:2`(例如`htb`)

### 从qdisc 出队然后交给硬件

> [!danger] 不要被上面的`handle tree` 所迷惑，数据从 root qdisc 入队，也需要从root qdisc出队。即内核只会调用 root qdisc 的 dequeue() 方法。

当内核决定从 qdisc dequeue packet 交给接口interface时，流程大致如下:
1. 向 root qdisc `1:` 发送一个dequeue request.
2. 如果是使用 `htb`， 则直接调用 `12:` 的 `disqueue()`  方法。
3. 如果不是`htb` , 可能通过上面的路径一步步选择达到 `12:`(猜测 )

## `PRIO` qdisc（优先级排队规则）

`PRIO` qdisc 不会 整形。只会根据设置的过滤器队流量进行分类:

![PRIO Qdisc](https://arthurchiao.art/assets/img/lartc-qdisc/prio-qdisc-1.gif)
其是`pfifo_fast` 的qdisc升级版。和`pfifo_fast` 比有如下区别

| 区别         | pfifo_fast        | PRIO qdisc                                          |
| ---------- | ----------------- | --------------------------------------------------- |
| 不同队列分类标准   | 数据包中的TOS字段        | Classifier                                          |
| 队列中的内容     | 排队的数据包            | 无队列，可以认为有`3+` 个不同优先级的 qdisc/class,由qdisc 再根据自己的策略排队 |
| dispatch行为 | 从队列中直接dispatch数据包 | 请求 qdisc 执行dispatch                                 |
| 队列数量       | 3                 | n(自定义)                                              |

和 `pfifo_test` 一样，当执行dequeue时，会先尝试 `:1`。只有当 `:1` 没有数据包，才会尝试 `:2`, 以此类推 `:3`

如下图:

![PRIO qdisc class pfifo](https://arthurchiao.art/assets/img/lartc-qdisc/prio-qdisc-2.gif)
整体流程如下:
**_入队_**:
当一个包enqueue到 PRIO qdisc 后，他会根据设置的filter选择一个class。并将包发送到这个class。

**_出队_**:
当从PRIO qdisc 取包时，会先尝试`:1`。如果没有再尝试更低优先级的bond。

***

> [!warning]  限制
> `PRIO` 没有流量整形的功能，所以其本质是一个 `work-conserving` 调度器
> 如果想让PRIO qdisc具有整形功能。
> 可以再外层嵌套一个classful qdisc，后者负责整形。

## 著名的 CBQ（Class Based Queueing）qdisc

**CBQ 是最复杂、最花哨、最少被理 解、也可能是最难用对的 qdisc**。 主要原因是CBQ因为与Linux工作方式不匹配导致其CQB算法经常不够精确。

CBQ不仅仅是一个class qdisc，还是一个 **shaper**。他作为一个shaper是不够优秀的，优秀的shape的工作方式是这样的：如果将 10Mbps 链接整形（限速）到1Mbps，那么要执行throttle 确保90%的时间都是空闲的。

但是**空闲时间是==很难测量==**，CBQ的工作方式是: 用硬件层连续两次请求数据的时间间隔（毫秒）来推算。来评估链路空闲状态。

但是这种测量方式经常不准确。因为我们不好评估接口的带宽。。。（因为各种原因导致其最终达不到指定带宽）。

### CQB shaping
回顾CBQ原理，我们期望通过 **等待** 的方式，让某条连读的带宽控制到期望值。所以他需要计算包之间的等待间隔。

我们规定下面变量:

| 变量                      | 含义                  |
| ----------------------- | ------------------- |
| $B$                     | 物理链路带宽（bandwidth）   |
| $R$                     | Class 分配的目标带宽（rate） |
| $L$                     | 数据包长度，单位为 bit       |
| $T_{\mathrm{busy}}$     | 数据包在物理链路上的发送时间      |
| $T_{\mathrm{interval}}$ | 理想的数据包发送间隔          |
| $T_{\mathrm{idle}}$     | 理想的链路空闲时间           |
**数据包实际占用链路时间**

$$
T_{\mathrm{busy}}=\frac{L}{B}
$$

**目标带宽对应的发送时间间隔**:
$$
T_{\mathrm{interval}}=\frac{L}{R}
$$

**为达到限速所需的等待时间(空闲时间)**

$$
T_{\mathrm{idle}}=\frac{L}{R} - \frac{L}{B}
$$

但是实际的空闲时间和理想空闲时间有偏差（因为 $B$ 值往往和理论值有偏差)
那么两个数据包发送完成的时间间隔为:
$$
\Delta t_{n}  = t_n - t_{n-1}
$$
第$n$个 数据包的理想时间间隔为:
$$
T_n=\frac{L_n}{R}
$$
计算理论与实际的偏差:

$$
idle_n = \Delta t_n - \frac{L_n}{R} \tag{1}
$$

我们用 **指数加权移动平均**(EWMA) 来计算，历史上的偏差值。（类似于 Linux EPLT 算法)。

具体算法在[[指数加权平均]]

假设:
- $A_n$：第 $n$ 次更新后的 `avgidle`
- $I_n$：本次计算出的 `idle`
- $W$：当前采样值的权重
- $k$：CBQ 的 `ewma_log` 参数

EWMA 计算公式:

$$
A_n = (1 - W) A_{n-1} + W I_n
$$
而权重为:
$$
W=\frac{1}{2^k} \tag{2}
$$
根据(1), (2) 可以看出:

越早的数据其权重越小，并且按照指数规律衰减($1-W$)

而$k$(即 `ewma_log`) 决定衰减因子，$k$越大, $W$ 越大，其衰减的越不明显。（也就是历史的影响越持久）

***
好，通过上面的方式，我们得出了 `avgidle`的值，我们需要用`avgidle`的值来辅助当前的限速策略:
首先介绍两个值:

| -       | 含义          | 作用                              |
| ------- | ----------- | ------------------------------- |
| minidle | avgidle的下限  | **避免历史带宽透支导致 Class 被暂停发送过长时间。** |
| maxidle | avgidle 的上限 | **防止长期空闲导致后续出现过大的突发流量（Burst）**  |

则有以下几种状态：

| avgidle           | 状态         | 策略                 |
| ----------------- | ---------- | ------------------ |
| $A>maxidle$       | 空闲额度过多     | 截断为 maxidle        |
| $0<A\leq maxidle$ | Underlimit | 允许参与发送调度           |
| $A=0$             | At-limit   | 计算下一次允许发送的时间       |
| $minidle\leq A<0$ | Overlimit  | 申请借用带宽，否则延迟发送      |
| $A<minidle$       | 超速程度过大     | 截断为 minidle，避免等待过久 |
(暂介绍到这里)
## HTB （Hierarchical Token Bucket，层级令牌桶）

`Martin Devera` 意识到 CBQ太复杂了，并且不适用于很多典型场景。于是设计出HTB。对下面场景很适用:
* 有一个固定带宽，想分割成几部分，分别用于不同目的
* 每个部分的带宽是有保证的
* 指定向其他部分借带宽

![HTB](https://arthurchiao.art/assets/img/lartc-qdisc/htb-borrow.png)

**HTB 的工作方式与 CBQ 类似，但不是借助于计算空闲时间（idle time）来实现整形**。 在内部，它其实是一个 classful TBF（令牌桶过滤器）—— 这也是它叫层级令牌桶（HTB） 的原因。

***

令牌桶算法在这不过多介绍，简单来说，令牌桶算法有两种使用方式:
* 固定配额分配：例如将某个链接的网络限制在5Mpbs
* 动态配额分配：允许在资源充足的情况下，使用额外的配额

而 HTB 的三个核心参数就是决定上述行为的 :

| 参数        | 含义                             |
| --------- | ------------------------------ |
| `rate`    | Class 的保证带宽                    |
| `ceil`    | Class 借用带宽后允许达到的最大带宽           |
| `quantum` | Class 参与轮询调度时的字节额度，影响竞争带宽的分配比例 |
* $rate = ceil$ : 类似于固定带宽分配
* $rate < ceil$ : 类似于动态带宽分配

# 参考链接
1. [【译】 《Linux 高级路由与流量控制手册（2012）》第九章：用 tc qdisc 管理 Linux 网络带宽](https://arthurchiao.art/blog/lartc-qdisc-zh/)
2. [【云顾问-混沌】Linux的网络管理神器-tc qdisc](https://cloud.tencent.com/developer/article/2298332)