# agentEnv 
## agentENV设计理念

`agentENV` ==没有镜像的概念==，只有`template`, `snapshot`。`template` 是指在镜像拉取后，使用该镜像启动一个虚拟机，并在虚拟机启动结束后，打一个快照,  形成一个模版，这个模版本质是一个快照，保存MicroVM的存储增量，内存变动增量，以及设备状态。**作为这个镜像==运行态==的==base version==**。后续，用户可以用该`template` fork  MicroVM。

而快照则是用户在MicroVM运行期间，将虚拟机pause，然后打一个快照。和template 底层逻辑一致。如下图:

**agentENV image pull to template:**
![[agentENV_template.excalidraw|900]]

**agentENV snapshot push:**

![[agentENV_snapshot.excalidraw|900]]

> [!summary] 快照和snapshot 在VMM看来都是基于 VM的snapshot，而无论是快照，还是模版，都可以fork虚拟机，然后在根据当前fork虚拟机创建snapshot

## agentENV实现

> [!info] 如果不考虑快照的远端存储，使用 `firecracker` 的 `File`类型的内存后端就可以满足需求。但是，我们要满足在多个节点之间共享快照，以及减少本地磁盘的空间占用的需求， 需要将快照存储在远端。而存储在远端有一个非常棘手的问题: ==按需加载==。

所以，`agentEnv` 主要在实现快照的远端存储方面做了额外设计。(常规的方案是使用UFFD, 但是agentENV 并没有这样做)。

首先，按照firecracker的设计，内存在打快照时，将memory diff 存储到文件。而我们如果要做disk 的增量存储，也可以将增量的block diff 存储到文件。而从文件内容来看，==其存储的都是raw data diff==。所以能不能在实现上，<mark style="background:#b1ffff">使用同一个存储后端框架</mark>？

![[agentENV abstract.excalidraw|550]]

答案是可以！`agentENV`一个很重要的设计，是将 块增量，以及内存增量，都用overlayBD技术链接后端存储。如下图所示:

![[agentenv_overview.excalidraw|700]]

`agentENV` ublk daemon 分别为内存与可写层准备了两个`ublk` 文件。这两个实体在 ublk daemon 看并无不同 -- 都是多层的块增量。但是 hypervisor(firecracker) 对内存和存储处理则不同:
* **内存**: 使用 mmap(, MAP_PRIVATE)进行映射，并将这个虚拟内存空间注册注册到kvm作为guest 内存
* **可写层块设备**: 完全由 `firecracker` VMM 模拟

这两种实现下，读写行为均不同。（不过不用纠结读）

| access<br>type | 内存                                                                                                                                                   | 块设备                                                                                                           |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| read           | 1.触发page fault, 由host kernel 通过向 /dev/ublkxxx发出IO请求fix PF<br>2.通过步骤一得到物理页，建立HVA->HPA以及GPA->HPA映射. 需要注意两个页表都需要做WP处理，以捕捉写操作                            | 1.由VMM模拟，并最终通过 io_uring 等相关读io接口请求/dev/ublkxxx<br>2.将相关数据填充到vring，并完成设备模拟                                     |
| write          | 假设之前已经做过读操作<br>1.触发WP PF(EPT violation) trap到KVM, KVM执行fault流程做COW<br>2.建立新的映射关系（此时无需WP处理）<br>3.根据需要记录脏页<br>4.创建快照时，会根据脏页记录信息，dump这些经过COW的增量匿名页，并上传。 | 1.由VMM模拟，并最终通过io_uring等相关写IO请求/dev/ublkxxx<br>2.由OverlayBD处理后端写请求，最终写入本地文件<br>3.创建快照时，可以将新增的增量存储文件进行垃圾回收，并上传。 |

# 附录
## A.1 "AgentENV 完全解读：当大规模多 Agent 强化学习需要一台"快照电脑" 章节总结
* **AgentENV 是一个自托管的 AI Agent 沙箱运行时平台，基于 Firecracker 微虚拟机（microVM），专门为大规模多 Agent RL 训练设计，支持极速快照、恢复和分叉。**
* `2.2.2 极速快照（Snapshot)` 章节中描述了创建快照downtime的性能指标。
* `2.4.1 overlaybd——分层块设备` 介绍了agentenv 使用`overlayBD` 作为==内存增量==存储.
	* (原文: overlaybd 是 AgentENV 最核心的存储创新。它是一个基于 **LSMT（Log Structured Merge Tree）** 的自研分层镜像格式。简而言之，它让**镜像按需加载**和**增量存储**成为可能。)
* `2.4.4 快照仓库（Snapshot Repository)` 
* `2.4.7 沙箱生命周期状态机`
