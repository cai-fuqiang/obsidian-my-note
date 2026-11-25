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
# 实现

`agentENV`, `E2B` 的MicroVM使用的是firecracker，我们先来看下，firecracker的快照支持哪些功能, 以及其限制:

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
* `firecracker` 创建快照的种类: [[01a-vm-snapshot-sandbox#full snapshot && diff snapshot|详细解释]]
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

## agentENV 

![[01a-agentENV-vm-snapshot#agentEnv设计理念]]

![[01a-agentENV-vm-snapshot#agentENV实现]]


## e2B

![[00-e2b]]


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

