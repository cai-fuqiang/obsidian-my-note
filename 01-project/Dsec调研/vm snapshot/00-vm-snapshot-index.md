---
share_link: https://share.note.sx/rl2avkim#gtv39MiX+CpUQMPsOsOH9Q
share_updated: 2026-11-16T18:53:37+08:00
---
# why need snapshot ?

> [!quote]  在链接 `[2]`的第一篇章节中，详细描述了, `Agent RL` 训练的步骤，以及为什么快照功能。下文内容，也主要来自于链接 `[1]`

**强化学习训练步骤**
```
1. 输入一个 Prompt（如"用 Python 写一个二叉树"）
2. LLM 生成一段 Response
3. 把这段 Response 放到真实环境中执行/验证
   - 代码沙箱：运行代码，看是否能通过测试用例
   - 数学题：最终计算结果是否等于标准答案
   - Agent 任务：能否完成浏览器操作、工具调用等多步流程
4. 根据执行结果计算 Reward（奖励分数）
5. 用 Reward 更新 LLM 参数
6. 回到步骤 1，不断迭代
```

**多 agent RL 则需要并行运行多个任务并并行执行获取结果并对比**
```
                同一个 Prompt
                      │
      ┌───────────────┼───────────────┐
      │               │               │
   Agent A         Agent B         Agent C
      │               │               │
   沙箱 1           沙箱 2           沙箱 3
      │               │               │
  执行结果 A       执行结果 B       执行结果 C
      │               │               │
  Reward A        Reward B        Reward C
      │               │               │
      └───────────────┼───────────────┘
                      │
              汇聚回训练器
```

> [!note] ==不同的沙箱请求不同的模型副本==, 这些模型返回不同的`Response`,  从而得到不同的`Reward`。 这些结果汇总给训练器，以用于<mark style="background:#b1ffff">更新模型参数</mark>。

**why need VM snapshot**: 

> [!bug] 下文 && 图 均来自deepseek chat，请辩证看

在多智能体 RL 训练中，VM 快照把完整联合环境状态冻结为可毫秒级复制、恢复、分叉和回滚的基元，以支撑高频 reset、并行采样起点一致、树搜索/反事实分支与确定性恢复，并通过父子快照链和黄金指针切换实现黄金起点的版本化演进与回退。


```mermaid
flowchart TB
    subgraph 快照DAG["快照 DAG（血缘 / 存储层）"]
        G0["Golden v0<br/>初始环境"]
        G0 --> C1["Checkpoint B<br/>课程阶段1"]
        C1 --> G1["Golden v1<br/>新黄金起点"]
        G1 --> C2["Checkpoint C"]
        C2 --> G2["Golden v2"]
        G0 --> B1["旧分支"]
        G1 --> B2["阶段1分支"]
        G2 --> B3["阶段2分支"]
    end

    subgraph 调度器["调度器（控制层）"]
        P["golden_ptr"] --> G1
        P -.->|"回滚时切回"| G0
    end
```

> [!note] 我简单的理解是，上一个章节汇聚回训练器后，可能会调整参数，重新运行（或者选取一个最好结果的分支），打一个快照，这个快照，就类似于黄金起点，再在这个起点上，重新执行上一章节中的 `多 agent RL`。 所以这种场景下，就需要创建快照，以及基于快照的分叉技术。
# agentENV 实现

`agentENV` 的MicroVM使用的是firecracker，我们先来看下，firecracker的快照支持哪些功能, 以及其限制:

> [!quote] 这部分内容主要来自: link `[1]`

## firecracker snapshot

### firecracker snapshot 需求 && 实现特点

* `firecracker` 保存哪些资源状态:
	* guest memory
	* emulate HW state
* `firecracker` 将资源状态保存的实体 -- <mark style="background:#b1ffff">文件</mark>, 文件包括:
	* guest memory file
	* microVM state file
	* zero or more disk file (这个由用户根据后端存储执行配置(实现))
* `firecracker` 创建快照的种类: [[00-vm-snapshot-index#full snapshot && diff snapshot|详细解释]]
	* full snapshot
	* diff snapshot
* `firecracker` 加载资源特点: <mark style="background:#b1ffff">共享</mark> , <mark style="background:#fdbfff">懒加载</mark>!
	* firecracker 允许多个MicroVM 之间<mark style="background:#b1ffff">共享内存页和只读磁盘</mark>
	* 在加载快照时，firecracker 不会从文件(内存) 中加载全部内容, 而是先对内存进行`MAP_PRIVATE` 映射。并在运行时，<mark style="background:#fdbfff">按需</mark>加载内存页。
	* <mark style="background:#b1ffff">后续对内存的写入则cow到匿名页中</mark>。
	* 这种方式优点: 快照加载特别快（类似于虚拟机post-copy downtime短) 。代价是必须在虚拟机生命周期中保存内存文件（浪费磁盘空间，但是懒加载可以解决一部分这个问题)
* `firecracker` 在打VM 快照时，虚拟机状态: `pause`

### full snapshot && diff snapshot
当前虚拟机处于pause 状态时，可以创建快照。快照有两种类型:
* full snapshot： 生成当前 vm state + 完整的内存
* diff snapshot:   生成当前 vm state + 快照创建后，被访问(修改) 的内存数据(这些数据存储在稀疏文件中)。

<mark style="background:#ff4d4f">Diff snapshot 无法直接恢复</mark>。<mark style="background:#affad1">需要与基础快照合并才能生成完整快照</mark>。
```
snapshot-editor edit-memory rebase \
     --memory-path path/to/base \
     --diff-path path/to/layer
```

执行上面命令后，base层将成为==一个==可恢复性的内存快照==文件==。

**diff snapshot 实现方式**
* KVM dirty tracking
* mincore: mincore可以查看一个`VA` 是否存在常驻内存。（读的话也能填充，所以这种方式得到的快照要大)

### restore
从快照恢复可以指定加载快照的内存后端类型(mem_backend 字段指定):
* File: 类似于qemu `memory-backend-file` 指定一个本地文件（或者块设备)
* UFFD: 使用专用的用户空间进程来处理发生在Guest memory 的缺页。
### 其他

其他重要章节:
* [Ensure continued network connectivity for clones](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md#ensure-continued-network-connectivity-for-clones)
* [snapshot security and uniqueness](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md#snapshot-security-and-uniqueness)
* [usespace notification of loading snapshots](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md#userspace-notifications-of-loading-snapshots), 可能用于处理应用程序恢复。
* [vsock device reset](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md#vsock-device-reset)

<!--* 从另一个Firecracker 进程的快照恢复出来的虚拟机上，可能会出现网络数据包丢失的情况。-->

### 总结图示
**load snapshot**
![[firecracker snapshot load.excalidraw|600]]
**save snapshot**
![[firecracker snapshot save.excalidraw|600]]


## agentEnv 在这一层面的优化

> [!info] 如果不考虑快照的远端存储，使用 `firecracker` 的 `File`类型的内存后端就可以满足需求。但是，我们要满足在多个节点之间共享快照，以及减少本地磁盘的空间占用的需求， 需要将快照存储在远端。而存储在远端有一个非常棘手的问题: ==按需加载==。

所以，`agentEnv` 主要在实现快照的远端存储方面做了额外设计。(常规的方案是使用UFFD, 但是agentENV 并没有这样做)。

首先，按照firecracker的设计，内存在打快照时，将memory diff 存储到文件。而我们如果要做disk 的增量存储，也可以将增量的block diff 存储到文件。而从文件内容来看，其存储的都是raw block diff。所以能不能在实现上，使用同一个存储后端框架？

![[agentENV abstract.excalidraw|550]]

答案是可以！`agentENV`一个很重要的设计，是将 块增量，以及内存增量，都用overlayBD技术链接后端存储。如下图所示:

![[agentenv_overview.excalidraw|700]]

`agentENV` ublk daemon 分别为内存与可写层准备了两个`ublk` 文件。这两个实体在 ublk daemon 看并无不同 -- 都是多层的块增量。但是 hypervisor(firecracker) 对内存和存储处理则不同:
* **内存**: 使用 mmap(, MAP_PRIVATE)进行映射，并将这个虚拟内存空间注册注册到kvm作为guest 内存
* **可写层块设备**: 完全由 `firecracker` VMM 模拟

这两种实现下，读写行为均不同。（不过不用纠结读）

| access<br>type | 内存                                                                                                                                                   | 块设备                                                                                                        |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| read           | 1.触发page fault, 由host kernel 通过向 /dev/ublkxxx发出IO请求fix PF<br>2.通过步骤一得到物理页，建立HVA->HPA以及GPA->HPA映射. 需要注意两个页表都需要做WP处理，以捕捉写操作                            | 1.由VMM模拟，并最终通过aio()等相关读io接口请求/dev/ublkxxx<br>2.将相关数据填充到vring，并完成设备模拟                                       |
| write          | 假设之前已经做过读操作<br>1.触发WP PF(EPT violation) trap到KVM, KVM执行fault流程做COW<br>2.建立新的映射关系（此时无需WP处理）<br>3.根据需要记录脏页<br>4.创建快照时，会根据脏页记录信息，dump这些经过COW的增量匿名页，并上传。 | 1.由VMM模拟，并最终通过aio()等相关写IO请求/dev/ublkxxx<br>2.由OverlayBD处理后端写请求，最终写入本地文件<br>3.创建快照时，可以将新增的增量存储文件进行垃圾回收，并上传。 |
# TODO
* [ ] 其他竞品快照技术调研
	* [x] agent ENV ✅ 2026-11-16
	* [ ] e2b
	* [ ] cube sandbox
# 参考链接
1. [Firecracker DOC: Firecracker Snapshotting](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md) :  需要重点走读的文档
	* 1.1 [Firecracker DOC: Handling snapshot memory loading](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/handling-page-faults-on-snapshot-resume.md)
2. [AgentENV 完全解读：当大规模多 Agent 强化学习需要一台"快照电脑"](https://github.com/kvcache-ai/AgentENV/issues/117)
3. [Kata doc: What Is VM Templating and How To Enable It](https://raw.githubusercontent.com/kata-containers/documentation/3dec84d1987dd2bc5eea1f4494b0fbce155cde9a/how-to/what-is-vm-templating-and-how-do-I-use-it.md#1)
4. Kata issue
	* 4.1 [Firecracker checkpoint/restore (snapshot a running VM, restore into a new pod)](https://github.com/kata-containers/kata-containers/issues/13754)
5. [Firecracker PR: 【v1.13.0】 Use mincore(2) to create diff snapshots without dirty page tracking](https://github.com/firecracker-microvm/firecracker/pull/5274)

**未引用链接**
1. [Agent沙盒基础设施实践：从DSec与AgentENV看调度层的选型与落地](https://roger-lv.github.io/2026/10/23/2026-10-23-Agent%E6%B2%99%E7%9B%92%E5%9F%BA%E7%A1%80%E8%AE%BE%E6%96%BD%E5%AE%9E%E8%B7%B5%EF%BC%9A%E4%BB%8EDSec%E4%B8%8EAgentENV%E7%9C%8B%E8%B0%83%E5%BA%A6%E5%B1%82%E7%9A%84%E9%80%89%E5%9E%8B%E4%B8%8E%E8%90%BD%E5%9C%B0/)

## A.1 "AgentENV 完全解读：当大规模多 Agent 强化学习需要一台"快照电脑" 章节总结
* **AgentENV 是一个自托管的 AI Agent 沙箱运行时平台，基于 Firecracker 微虚拟机（microVM），专门为大规模多 Agent RL 训练设计，支持极速快照、恢复和分叉。**
* `2.2.2 极速快照（Snapshot)` 章节中描述了创建快照downtime的性能指标。
* `2.4.1 overlaybd——分层块设备` 介绍了agentenv 使用`overlayBD` 作为==内存增量==存储.
	* (原文: overlaybd 是 AgentENV 最核心的存储创新。它是一个基于 **LSMT（Log Structured Merge Tree）** 的自研分层镜像格式。简而言之，它让**镜像按需加载**和**增量存储**成为可能。)
* `2.4.4 快照仓库（Snapshot Repository)` 
* `2.4.7 沙箱生命周期状态机`
