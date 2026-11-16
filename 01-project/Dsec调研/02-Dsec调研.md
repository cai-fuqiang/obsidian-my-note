---
share_link: https://share.note.sx/11s91hug#vCwlUdsCPzD4QbHsdQuh4w
share_updated: 2026-11-10T22:27:36+08:00
---
# Dsec background

## 应用场景

Dsec 主要用于大规模代理的训练于评估。训练的过程大概如下:
* 使用当前模型与沙箱互动
	* 读取文件，发出工具调用，执行命令，观察输出，为每个任务生成轨迹
	* 对轨迹机型评分
	* 调参
周期性评估与执行路径类似。

## 负载特点 && 对系统要求


* 满足突发创建大量沙盒
	* 部署和评估工作会以爆发式特点创建沙盒, [[Dsec-paper.pdf#page=2&selection=42,0,43,35|📖 单个作业可能会请求32K 个沙箱]]
* 沙箱必须以高密运行
	* 沙箱通常会等待LLM 产生下一步动作，所以CPU利用率较低
	* 生产中， [[Dsec-paper.pdf#page=2&selection=52,13,53,18|📖 允许单个节点运行 800 microVM, 3200 containers]]
* 需要降低沙箱的内存使用(内存回收)
	* 代理沙盒时stagefull and long-lived.  **所以即使其在==CPU空闲时==，还会有一些常驻的资源占用**,  通常是内存:
		* guest pagecache
		* host pagecache
	* 这些常驻内存限制了集群容量，因此内存共享和回收成为重要的平台要求。
* <font color="#bfbfbf">代理工作高度差异化</font>
	* 在所需的系统功能，隔离强度，有不同的需求
	* 单一沙箱类型无法cover这些需求，例如 轻量function call适合短任务，而VM适合依赖完整商业操作系统的任务
	* (这个可以先不关注)
* <font color="#d8d8d8"> agent 执行不可信（不关注)</font>
*  <font color="#d8d8d8">代理执行可中断</font>

## 挑战
### 突发请求

每个任务会创建大量沙箱, 甚至达到上千个MicroVM甚至上万个 (p90=7969表示90%在7969之内，10%大于7968, 也就是说对于container而言，有50%的请求大于2528，有10%的请求大于7969，有1%的少量请求大于16388)
![[Dsec-paper.pdf#page=9&rect=138,205,501,361|📖]]

这些容器的资源占用:

![[Dsec-paper.pdf#page=10&rect=132,574,467,754|📖]]
> [!notion] 
> container 比较明显，其内存和cpu在沙箱创建和结束时，会有比较高的占用。而在整个生命周期内，其会有持续的突刺，但是长时间都处于低占用状态。
> 
> `MicroVM` 特点则是有平稳的CPU和内存占用（不是很理解)


### 环境多样性 && setup 压力
在一个生产周期内, 容器后段服务了 11226 个base image 和 102171个 workspace， MicroVM  使用了两个base images 以及 53590 workspace。平台还提供了 103 tookkits, 67.8%的沙箱都需要 至少一个 workspace or toolkit.

![[Dsec-paper.pdf#page=10&rect=128,173,472,241|📖]]

所以 {base-image, workspace, toolkits} 使用一个OCI来维护时，更新其中一个组件，就会面临，重建两个组件乘积的镜像数量，所以，其抵挡不住各个层组件的频繁更新。

文中还提到了两种方案:
* 将workspace 和toolkit 作为压缩包发布，在容器启动时，在容器中解压，但是这会带来明显的CPU和 I/O开销。
* 将workspace和toolkit作为host和只读目录，并bind-mount到沙箱中，但是bind 会隐藏下层目录，这不符合目录层级要求。另外只读也不行，有些组件会向其安装目录中写东西(例如，Python 会创建 `__pycache__` 目录), 所以bind方案也不能用

### 稀疏利用率 && 高密运行

90% 的container/ MicroVM 使用不超过他们CPU 请求量的5%，（例如，请求一个vcpu，但是其往往利用 5% cpu 占用率). 所以其天然的适合超分。而内存超分，对内存和CPU都有一些要求:
* 内存超分: 合理的内存回收和缓存共享
* CPU超分: 需要降低超分CPU 对延迟敏感型任务的 影响(不关注)

(下图展示了 90%(CDF = 0.9) 的Micro VM 和 container 的 CPU利用率不超过5%(used/requested(%) = 5), 而 container内存 90% 不超过10%， microVM 90% 使用不超过30% )
![[Dsec-paper.pdf#page=11&rect=136,185,457,351|📖]]

而从前面提到过，cpu利用率并不是持续占用，所以，内存回收在这样的密度下显得更重要。

PS 单节点，容器运行情况:

![[Dsec-paper.pdf#page=12&rect=125,566,474,727|📖]]
(在4-5h时，有超过1000+ 个container 和 400+ 个microVM 同时运行)

而每个容器lifetime:

![[Dsec-paper.pdf#page=12&rect=141,371,460,532|📖]]
中位数(p50) 时 15min +, 而p99 在200min+. 运行时间很长。

而对于MicroVM来说，其内存超分有以下挑战:
* 其虚拟块设备的缓存，在host，guest中各有一个副本
* Guest中的 free page 不会主动报告给host让其回收
* Guest因为内存占用未达到其请求内存量的水位线，不会主动发起内存回收。

这些因素，都会影响 MicroVM场景下, 内存超分的程度。

### 大的工作镜像 && 低扇出

一个工作周内活跃的存储大小为 130TB。而下图则显示每个镜像的低扇出:
![[Dsec-paper.pdf#page=13&rect=120,459,459,623|📖]]
container 中位数 3，P90 为28.而microVM，中位数1，p90为3.（非常低的扇出). 而创建大量沙箱时，又需要拉取镜像，会给 image pull service带来非常大的压力。

(下图也统计了，不同的负载访问实际访问的磁盘数据和总镜像大小的占比)

![[Dsec-paper.pdf#page=13&rect=139,324,455,384|📖]]

### 总结

| 挑战                          | 解决方法                |
| --------------------------- | ------------------- |
| 突发请求量大                      | 提升容器的启动速度 && 水平可扩展性 |
| 环境多样性导致单一OCI无法满足各个层的频繁更新    | 多个OCI（下面介绍)         |
| 稀疏利用率天然适合高密运行，但是高密运行内存占用是瓶颈 | 合理的缓存共享和内存回收        |
| 大镜像工作集 和低扇出                 | 懒加载                 |

# Dsec 实现方案

## 总架构

![[Dsec-paper.pdf#page=6&rect=63,205,543,480|Dsec-paper, p.6]]

![[Dsec-paper.pdf#page=14&rect=84,548,512,756|📖]]

## 可组合的环境层

让
* base OS
* workspace
* toolkit 
成为逻辑上独立的层，他们有自己的生命周期:

![[Dsec-paper.pdf#page=11&rect=74,593,541,754|📖]]
我的理解是，图中的{base ,workspace,toolkit} 都是一个独立的OCI镜像，这样每次更新一个组件，只需要更新其组件所在的"大层" 的OCI 镜像。

而这些层之间怎么组合呢？对于container来说，仍然是使用 overlayfs 组合，而对于MicroVM。由于其需要提供给guest一个block设备作为只读层，而其baseOS又特别少，所以，[[Dsec-paper.pdf#page=15&selection=0,0,1,61|📖 其把base image 和 toolkit 打包成一个独立镜像。]] (感觉对于MicroVM来说，跟没做一样。)

## 高密度资源管理

**_内存_**:

`virtio-pmem + DAX` 可以让使用同一镜像的Guest 共享host的pagecache。

![[virtio-pmem share pagecache.excalidraw|900]]

但是 使用`virtio-pmem` 并不是没有代价，首先`virtio-pmem` 会在guest中映射出一份物理地址空间，图中的蓝色部分，guest OS要为其维护元数据 (`struct page[]`), 而 struct page 大小为64-byte，如果guest使用 4K-byte粒度的page， 其元数据和数据的比例为: 
$$
\frac{64}{4096} = \frac{1}{64} \approx 0.015
$$

我们举个例子, 在一个物理节点中，峰值运行1000个microVM，这些microVM，使用1GB的镜像，此时这些guest共额外维护struct page:
$$
1000 * 1G * \frac{1}{64} = 15G
$$
15G, 如果镜像为2G，则需要额外维护30G的数据。而从deepseek统计来看，镜像几乎都在4GB+，<mark style="background:#ff4d4f">所以其并不一定省内存</mark>。Patch <sup>11</sup> 可能会缓解这个问题，未调研。

另外，通过DAX 的virtio-pmem访问需要<mark style="background:#b1ffff">同步</mark>处理建立映射并提供backing data。但是通过`virtio-blk`路径可能受益于Guest的预读以及 batch block I/O。所以其在写侧，尤其是顺序写，性能不如virtio-blk。

==而如果使用`virito-blk`, 无法实现guest/host的pagecache共享。会造成内存浪费==。
***

Dsec 平衡了 `virtio-pmem`, `virtio-blk`。其使用`virtio-pmem + DAX + EROFS文件系统` 实现了只读层，`virtio-blk + ext4`实现可写层，并在Guest中通过overlay 将这两层融合成 guest rootfs。

![[Dsec-rootfs.excalidraw|600]]

但是随之带来一个问题，vritio-blk 不支持缓存共享，如何避免Guest Page cache 不必要占用。Dsec 采用了: Damon + virtio-ballon 技术。由Damon 回收内存(Guest used - Guest free，free-pages由 virtio-ballon 报告给Host，将这些内存在host端变为free)

![[Damon+virtio-ballon.excalidraw|800]]

## 可扩展的image分发 + 按需加载

由于Sandbox 运行时，所访问的实际数据只占用镜像全部数据的很小一部分。所以很适合按需加载，按需加载不仅仅解决了容器启动拉镜像慢的问题，同时解决了，计算节点的存储容量问题。

Dsec将镜像存储到 3FS中。3FS有个特点，就是在处理顺序读很高效，但是处理小的随机写很低效。于是Dsec采用下面的设计:
* 写存储到本地
* 读按需批量的从远端读取(和nydus相同)
* metadata 最好保持本地化(nydus rafsv5/v6 也是如此)

同时Dsec为了减少 EROFS 组合层(overlayFS) 带来的开销，在连续层的阈值内(3GB) ，离线merge成一个 EROFS image 层。

而对于MicroVM，整套写层的设计方案，并不能照搬 Container, 主要因为:

> [!note] Docker overlay2 driver 不能使用 overlayfs-backed data directory (因为Dsec有 docker-in-microVM 场景)。其中有一个解决方案是，通过 `virtio-fs` 解决, 但是 firecracker 不支持 `virtio-fs`

所以, `Dsec` 引入了 基于 OverlayBD的可写层，`OverlayBD` 主要为 microVM 提供了可写的ext4 可写层，另外也为 `docker-in-microVM`提供了 `Docker‘s data root`

如下图:

![[container_vs_microvm_storage.excalidraw|900]]
附录 [[#A.1 overlayBD]] 中概述了 overlayBD的实现。

# 其他主流的存储方案

## virtiofs_DAX + nydus

[[#A.1 overlayBD|后面章节]] 中提到，nydus 和 overlayBD是为解决容器场景下镜像分发这同一需求的两套不同方向的解决方案，使用nydus 同样能满足按需加载，`virtiofs + DAX` 也同样能解决缓存共享问题，并且`virtiofs/nydus` 直接集成到 dragonball 中，使得整个的io路径大大缩短。

virtiofs 常规路径 vs dragonball 路径:

![[dragonball_nydus.excalidraw|900]]
nydus in  hypervisor的好处是，不再让Hypervisor 和 Nydusd 通过 FUSE 这套框架来通信，而是直接在 hypervisor 内部就能完成nydus相关逻辑处理（例如P2P分发，按需加载)。减少数据copy和上下文切换。(EROFS+fscache也能解决这个问题，但是其主要使用于runc场景，在dragonball场景下，并不能提效，见 [[#A.2 EROFS + fscache]])

而 virtiofs device本身支持DAX功能, 如下图所示:

![[virtiofs DAX.excalidraw|600]]

`virtiofs`和`virtio-pmem`设备一样，其在PCIe侧通过暴露 `share memory cap`, 让guest host能够通过pcie bar 空间，来实现Guest/Host见内存共享。(和vring不同哈，vring共享内存，是让Host能够访问guest内存，而virtio share memory cap 是 让Guest 能够访问Host的某些内存)。

但是和`virtio-pmem` 不同的是，`virtio-fs`本身是基于文件的，所以其为了满足多个文件共同使用这个bar space。将这个bar space 分割成多个windows，每个window 固定大小为2M（内核写死), 其整个space的大小可由 hypervisor指定。**而每个window在==某一时刻，只能服务于某个文件的某个区间==**。这就导致，有大量的文件访问时，可能面临cache 被 evict 的问题。但是如果将这个BAR设置的足够大，就会面临和`virtio-pmem` 一样的问题：struct page 元数据，占用内存过高。所以，对于virtio-fs来说，这个策略即灵活，同时也具有挑战。

> [!note] 阿里针对virtiofs DAX做了一些额外的优化，见 [[#A.3 virtiofs per-inode DAX]]

**_可写层_**

在该方案中，通过guest passthough host rw dir 在guest中通过overlayfs聚合成root mnt，或者在host中将可写目录和只读目录通过overlayfs 聚合成root mnt，然后通过virtiofs 暴露该目录提供可写层。

总之，可写层最终位于<mark style="background:#affad1">host上的一个可写目录</mark>。

## runD: virtio-fs ro+virtio-blk rw

runD测试了virtiofs和virtio-blk在各个类型的IO负载下的性能, 其中:
* dev-mapper: host 通过virtio-blk 模拟设备
* ext4+overlayfs: runc容器

[[rund.pdf#page=5&selection=55,0,60,1|📖论文中提到, 在默认配置下 (cache enable)]], 根据下图, virito-blk在随机，顺序写场景下，性能比`virtio-fs`好很多，但是在读场景下，并没有明显优势。

> [!bug]  下图画的有点问题，第三，四象限，没有体现出rand-read有优势，而且，从第二第三象限来看，bufferIO `seq-read`性能竟然不及 DirectIO。。。我怀疑是 rand write和seq read 标反.

![[rund.pdf#page=5&rect=38,528,302,726|rund, p.5]]

于是，RUND 引入了virtio-blk可写层，为了减少准备virtio-blk镜像的实现，其用了reflink技术，简单来说，其准备了一个per-node(计算节点)的virtio-blk镜像，如果沙箱创建任务到达，通过reflink快速创建一个为沙盒可写层使用的独占镜像，但是创建的这个镜像并未占用实际的数据块，当microVM 触发对该盘的写动作时，则copy-on-write 原始镜像到新的文件。
![[rund.pdf#page=7&rect=321,573,555,729|📖]]
> [!note] RunD的该设计用于FnCall 场景。函数计算是无状态的，沙箱内产生的本地内存/存储中的数据不会被后续的函数使用。所以，runD设计的 可写层，是一个 volatile block device。但是这个 `voliatile block device` 是否适合于 强化训练学习场景的 statefull microVM。需要进一步调研

> [!question] 在Dsec 论文中, 并未关心microVM的写性能，其主要关心，容器突发启动和高密运行。而RunD 使用virtio-blk 实现读写分离
> 那么写操作的性能，对安全容器启动性能是否有很大影响，需要进一步测试。 

##  EROFS image + Blobfs + DAX
`virtiofs` 在访问元数据以及修改元数据时，会通过FUSE 请求host，从而带来一定的开销，而nydus 支持 RAFSv6( base erofs)  + guest kernel 支持 `EROFS` filesystem , 这样就可以让guest 直接挂载EROFS文件系统，而非挂载virtiofs。

[[EROFS_What_Are_We_Doing_Now_For_Containers.pdf#page=10&rect=960,-323,1558,6|Link]]

其做法是，将 EROFS的 bootstrap(元数据), Blob(数据) 部分，通过`virtioFS`暴露,  通过virtiofs DAX feature实现缓存共享。而Nydusd 也不收到fuse请求后，直接根据其请求的blob文件的偏移，按需加载 blob 文件的块。

这样做的好处是
* guest可以快速获取元数据（不用每次都向Host 发送FUSE 请求）。
* virtioFS DAX feature 粒度不再以文件为单位，而是以类似于某些块为单位，这样更有利于数据预取。另外，结合EROFS 的尾部加载技术，可以避免小文件带来的 evict DAX window带来的性能损失。

##  unified block device model

当前kata社区 存储的演进方向是，逐渐舍弃 virtiofs，走向以块设备提供。<sup>3</sup>

> **Storage: a modernized block device model**
>
> The new Rust runtime brings an improved approach to how block storage (internally referred to as BlockModern) is managed in Kata Containers. Runtime-rs will perform more consistently and reliably for storage-heavy workloads, especially in a Kubernetes environment.
> 
> Functionality includes:
> 
> * A unified block device model across QEMU, Cloud Hypervisor, and<mark style="background:#affad1"> Dragonball.</mark>
> * Improved reliability for device hot-plug/unplug. More reliable block device hot-plug and hot-unplug, including better error handling and rollback if something fails.
> * Optimization for thin-provisioned storage with discard and unmap support, requires the underlying hypervisor to also support this functionality.
> * Improved support for virtio-scsi as a container root filesystem driver.
> * Implementing the support for integrity-verified root filesystems with dm-verity and GPT/VMDK.

而 RO层，已经实现了 VMDK 完成多个EROFS image 整合成一个块设备。这个块设备是EROFS 文件系统，所以可以在guest中直接挂载。而在透入一个 块设备（例如ext4 文件系统）。在guest中通过overlayfs整合成rootfs目录。

```
  Host                                        Guest VM
  ====                                        ========

  containerd                                  kata-agent
      |                                           |
      v                                           v
  EROFS snapshotter                           1. mount ext4 /dev/vdX
      |                                          (writable upper)
      |-- Mount[0]: ext4 rw layer                 |
      |     (block device on host)            2. mount erofs /dev/vdY
      |                                          (read-only lower)
      |-- Mount[1]: erofs layers                  |
      |     source: layer.erofs               3. overlay mount
      |     device=extra1.erofs                  lowerdir=<erofs_mount>
      |     device=extra2.erofs                  upperdir=<ext4_mount>/upper
      |                                          workdir=<ext4_mount>/work
      v                                           |
  runtime-rs                                      v
      |                                       container rootfs
      |-- single erofs: attach as Raw            ready
      |-- multi erofs:  generate VMDK
      |     descriptor + attach as Vmdk
      |
      v
  QEMU (virtio-blk)
      |-- /dev/vdX: ext4 rw layer
      |-- /dev/vdY: erofs layer(s)
```

(上图来自<sup>5</sup>)

***

但是目前 EROFS snapshotter 只具备一些基础功能，而没有实现按需加载和P2P分发。另外，没有了virtiofs DAX功能，需要额外的设备解决。个人猜测，还是通过virtio-pmem 解决<sup>6</sup>。


# 社区关于这些技术的态度

## virtio-pmem

阿里的 `Chengyu Fu` 在 <sup>6</sup> 中提交了对 `virtio-pmem` 的dragonball支持，而`fidencio` 表示强烈反对，认为 virtio-pmem存在很高的安全隐患:

> We have removed PMEM support as it's a security nightmare. I'm not that fond of re-adding it.

而 `Apokleos` , `lifupan` (来自蚂蚁) 则有一些不同意见，认为在移除virtio-pmem 时，没有过多讨论，以及当前AI沙盒场景，很依赖virtio-pmem 来降低每个虚拟机的内存占用。

## overlayBD
`overlayBD` 维护者提交 <sup>9</sup> 。它的核心内容是提议在 Linux 内核的 device-mapper（DM）框架下，增加对 **OverlayBD 容器镜像格式**的原生支持。该提案在邮件列表上引发了 maintainer（维护者）反对。

* **Mike Snitzer** 怀疑这个方案是否真的比基于文件系统的方案（能实现多个容器间镜像数据的 **page cache 共享**）性能更好。另外，也和基于overlayfs+EROFS 的主流方案完全违背。
 * **gaoxiang** 观点更加直接，认为当前基于块的存储方案，会带来相当高的复杂度。基于文件才是未来。另外他认为，在缓存共享方面，其和基于文件相比，会有较大的性能差异。(虽然提交者认为可以使用virito-pmem + DAX解决，但是两个人在这块争论明显带有感情色彩。没有看懂他们想表达什么)
* 总之，<mark style="background:#affad1">overlayBD在社区不被接纳</mark>。而从社区活跃度来看，nydus 也比overlayBD更加活跃。
## EROFS block

目前社区就是要围绕EROFS 打造整个基于block device 的存储链。包括:
* EROFS snapshotter
* VMDK support for hypervisor, link <sup>7</sup> 提交了dragonball侧对 VMDK的支持。(还未合入，maintainer表示合理)
* nydusd: 通过 UFFD 技术，实现了 对kata侧 `virtio-pmem` 的支持。<sup>8</sup>

***

另外，在Cube Sandbox社区中, EROFS 也引起了非常强烈的讨论。

首先在 link<sup>12</sup> (`2026.05`中下旬) 中:
* 该ISSUE 提交初衷: MicroVM rootfs 使用 EROFS compression format
	* novahe 提了一个PR，旨在引入 EROFS 在 rootfs(类似于kata的ext4 rootfs), 以使用 EROFS 的压缩技术(镜像使用 EROFS format比ext4 占用空间小), 以获取更高的冷启动 + 分发性能
	* kinwin 随后提到，当前CUBE 在每个节点都部署了一个 用于 MicroVM启动的 ext4的镜像，这个镜像被节点中的所有的MicroVM共享(Kata也是这样),<mark style="background:#affad1"> 并使用 pmem 共享缓存</mark>,  所以上面的提到的优化，不适用于 CUBE, **kinwin 建议将优化聚焦于 ==container images==**
	* 随后 novahe 也提到，压缩的 EROFS 镜像，无法通过 `FSDAX` 共享缓存。所以其之后聚焦于 container images 改造优化
* EROFS && Traditional OCI image layer
	* charliegxu 寻求大家在 使用 EROFS image  layer 设计上的共识，关于这个话题，社区展开了很多讨论（各个公司的大佬)
	* charliegxu 认为，如果用 EROFS + virtio-blk, 则同virtio-fs相比，失去了缓存共享能力。内存占用变高
	* novahe 总结了 当前 containerd (EROFS snapshotter) 的一些现状
		* EROFS snapshotter 为每个 OCI 层都构建了一个 layer.erofs. 他认为在cubesandbox 中使用可能会有下面的局限:
			* Hypervisor Device Slot Limits: 因为有多个层，这些多个层不使用overlayfs 在host上聚合，则将每个层都通过virtio-pmem 设备暴露给guest，但是有些OCI镜像（标准镜像）包含10-20层。导致PCI 设备插槽可能不够用。
			* 在guest中将多个EROFS mountpoint 通过overlayfs 聚合引入明显的IO延迟，冷启动慢
			* 上游 通过 VMDK 扁平化各个层，但是CUBE 不支持
		* 另外，其也提到了缓存共享： 其认为，ext4 虽然镜像大，但是可以用DAX 进行缓存共享。而EROFS虽然小但是不能用DAX缓存共享，他认为可能是EROFS无法用于 container images的一个重要原因（我认为他错误的认为，EROFS 必须压缩数据)
		* 另外，他们要实现按需加载镜像。所以，他认为 EROFS, NyDus, userspace block backends是一个非常有前景的方向。既能减少IO栈开销，又能实现延迟拉取，还能实现高密（内存）。
	* 随后，重量级角色 GaoXiang 说了下EROFS 的现状：
		* 首先 **EROFS 本身在kernel fs 层支持了 FsDax, 但前提是数据不能压缩**
		* 他提到一个解决方案是，在host上讲压缩镜像转换为不压缩的。容器直接使用未压缩的文件系统
		* 另外，GaoXiang总结了当前为MicroVM提供的块聚合的方案: **fsmerge/GPT + vmdk, 最终展现给Guest是<mark style="background:#affad1">单个</mark>EROFS 的块设备**
		* 缓存共享方面，如果使用 DAX+  EROFS, <mark style="background:#b1ffff" > pagecache也能按照层共享</mark>（而不是image共享！）
* EROFS 与和现存方案的对比
	* GaoXiang
		* <mark style="background:#b1ffff">高翔认为使用 overlayfs + virtiofs 性能会差</mark>。
		* 原文: how? you mean ext4 unpacking + overlayfs or some other alternatives? <font color="#ff0000">how does this approach pass into the guest, virtiofs? that performance will be bad.</font> -- I don't get the overall point.
	* kinwin 评估了当前的Cube 方案和EROFS 的前景，
		* 当前cube 的方案(内部)（看起来是通过Ext4 block)  可以实现块级去重和懒加载。而EROFS的压缩可能用途不大（因为数据中心内部带宽已经非常大)。其也提到，EROFS的天然的块机制进行分块去重和懒加载，这将在解决实际的存储消耗，带宽消耗和冷启动方面会带来显著的优势。
		* 其提到开源版本使用`containerd`内置的镜像管理机制，通过virtiofs 镜像呈现给沙箱。<mark style="background:#ff4d4f">并提到在实际的部署场景中，性能够用了</mark>(In the open-source version, we manage container rootfs on the host using the built-in image management mechanism of containerd, and present the images to the sandbox through virtiofs. <font color="#ff0000">This method has sufficient performance in actual deployment scenarios</font>)。
	* GaoXiang 希望 kinwin 可以在cube中 启用containerd 的erofs snapshotter。他个人特别希望能构建一个使用EROFS snapshotter而非用virtiofs的 开源方案。
	* novahe 提到当前引用EROFS 的阻力，以及展望
		* 如果EROFS 现在无法实现块级去重和延迟加载的话，那么引入它几乎没有价值。他提到目前开源的方案，erofs snapshotter + virtiofs 仅仅实现了块级去重。
		* 他发现了两个PR，即<sup>8,14</sup> 大概的想法是，nydus 和CH 组合实现了 <mark style="background:#b1ffff">virtio-pmem  + userspace storage backend</mark> 。这样达到了:
			* ==使用块存储==
			* ==virtio-pmem+DAX 缓存共享==
			* ==nydusd 延迟加载==
		* 他认为上面的方案很值得开发

总结:
* 未达成共识:  现存方案是否性能足够
	* 大家并未在 块存储和文件存储性能是否够用这个话题上达成共识，GaoXiang 认为性能低，而kinwin认为在大部分实际负载中，够用了
* 达成共识: 未来方向
	* EROFS block.
	* 目前很值得开发的方向
		* erofs block layer merge: VMDK
		* block storage + DAX: support virtio-pmem + DAX (缓存加载)
		* userspace block backend to support lazy downloading.


***
 而在link<sup>14</sup>, 则是cube这边，针对EROFS 的实现。实现了基于EROFS 的延迟拉取。主要由下面几部分构成:
 * 将rootfs 转换为 EROFS
	 * 将ext4 rootfs 转换成未压缩的EROFS 
 * intruduce lazy pulling via FUSE
	 * 现在的想法是不适配nydus，而逝采用FUSE 的方式，暴露一个EROFS file，然后将这个file 作为 virtio-pmem的存储后端，访问EROFS file时，由一个FUSE server process 处理延迟加载
 * build/download EROFS images
	 * **Build per-layer Blobs**:  将每个OCI层转换为 EROFS metadata和 ro data Blob, 将Blob发布到S3
	 * **Merge metadata** : 使用 `erofs-utils` 将多个元数据 merge  成一个，最终将这个 final metadata发布到s3作为最终镜像
	 * **Assemble the node's backing file**: lazy Mode中, 下载合并后的元数据，和Blob references(这个不知道是啥), FUSE helper使用这些信息，先呈现一个完整的EROFS 文件系统。访问到缺失数据时，再按需拉取。



# 其他友商产品

| -                | 阿里云-Fc            | 火山引擎 沙箱           | 阿里云 agent sandbox |
| ---------------- | ----------------- | ----------------- | ----------------- |
| 启动盘              | virtio-pmem + DAX | virtio-pmem + DAX | virtio-blk        |
| runtime disk     | virtiofs + noDAX  | virtiofs + noDAX  | (和上面一块盘)          |
| 可写层              | virtiofs          | virtiofs          | (和上面一块盘)          |
| 是否有virtio-ballon | N                 | N                 | Y                 |
具体细节见:

* [[阿里云 -- FC | 阿里云FunCall]]
* [[阿里云 - agent 沙箱 | 阿里云 agent sandbox]]
* [[火山引擎 - 沙箱 | 火山引擎沙箱]]

# TODO

* [ ] Dsec 为什么要使用 overlayBD 实现可写层，而不是像 RunD 一样，通过一个本地文件 作为virtio-blk盘提供可写层。论文中并未提到。这块需要向社区问下。
* [ ] Dsec 论文以及RunD 论文并未提到，virtio-pmem 和virtiofs IO侧的性能差异。需要测试下。
* [ ] RunD 论文并未展示，读写分离带来的性能提升。（我个人认为主要关注对容器启动的性能提升? other question: 什么时候算是安全容器启动完成?)
* [ ] EROFS snapshotter + nydus 的可行性调研。(recommand)
* [ ] agent sandbox snapshot 功能
# 附录
##  A.1 overlayBD 

### overlayBD vs Nydus

`overlayBD` 是阿里研发的基于 <font color="#d83931" size="5">块</font>的镜像分发方案，而 `nydus` 是阿里和字节等多个厂商合作研发的基于 <font color="#00b050" size="5">文件</font>的镜像分发方案，两者是<mark style="background:#affad1">竞品</mark>。

基于文件分发和基于块分发的优劣:

| -            | 基于文件分发(nydus) | 基于块分发(overlayBD) | 解释                                                                                                                                     |
| ------------ | ------------- | ---------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 安全性          | 低             | 高                | 基于文件分发，软件栈长且复杂, 较长的软件栈容器收到攻击 -- overlayfs + fuse + virtiofs，而安全性是公有云需要严格考虑的问题之一。                                                       |
| 与文件系统兼容性     | 低             | 高                | 基于文件分发，可能不能很好利用高级文件系统的特性(xfs, btrfs ....)                                                                                              |
| OCI 兼容性      | 高             | 低                | overlayBD实际上是基于块的快照技术，本层快照，其非常依赖于上一层，甚至上多层的快照状态。很难做到镜像层共享。（不知道overlayBD有没有解决，怎么解决的）                                                    |
| 写大文件效率       | 低             | 高                | 基于文件的可写层一般采用overlayfs，而overlayfs写文件往往要copy 完整的只读层的文件到写层。而基于块的只需要copy 一个块。（512/4096 byte)                                               |
| 其他系统兼容性      | 低             | 高                | 可以支持windows unikernel 等系统。                                                                                                             |
| 缓存共享         | 支持            | 不支持              | 基于文件分发，可以通过virtiofs+DAX实现和host的缓存共享，而overlayBD则需要想额外的办法，例如，读写盘分离，读盘通过virtio-pmem + DAX 解决缓存共享问题。                                       |
| P2P分发        | 支持            | 支持               | --                                                                                                                                     |
| 懒加载          | 支持            | 支持               | nydus 通过 rafs v5, rafs v6 支持数据与元数据分离，进通过元数据部分，snapshotter就可以挂载。<br>而 overlayBD的元数据部分实际上是关于block层的元数据。。。<br>（例如该层写了哪些块，这些块在数据区的实际index) |
| containerd支持 | 支持            | 支持               | overlayBD也是containerd的一个非核心项目                                                                                                          |
可以发现，overlayBD 在安全性，以及写大文件效率方面具有优势。但是其最大的问题还是其作为基于块的分层天然和基于文件的OCI 分层冲突。

两者实现如下图所示:

基于文件(nydus):
![[Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment.pdf#page=3&rect=44,650,298,731|Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment, p.3]]
基于块(overlayBD):
![[Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment.pdf#page=5&rect=45,647,299,737|Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment, p.5]]

### overlayBD 可写层实现

`overlayBD` 可写层，则是实现了两个本地的文件:
* index file
* data file

而每次写入，则在Index 文件中<font color="#ff0000">追加</font>要写入块的index，而Data 文件中则<font color="#ff0000">追加</font>要写入块的实际数据，而在commit时，这样文件中将会产生一些垃圾数据。如果产生的垃圾数据超过阈值，则将live data copy 到new file，并删除old file。
![[Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment.pdf#page=8&rect=50,649,296,740|Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment, p.8]]

### overlayBD 如何用于 RUNC RUND

**_runc_**

overlayBD 编写了`vrbd` 模块，用来提供`vrbd`设备给runc挂载用。

![[Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment.pdf#page=9&rect=44,567,303,730|Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment, p.9]]

到达虚拟设备的设备的IO request，由内核转发给用户态的 `lsmd`, 而`lsmd`守护进程负责协调与后端存储的 P2P分发和按需加载。

**_rund_**
overlayBD起初的目标是在hypervisor中直接实现 overlayBD的 设备模拟(DADI block driver in hypervisor(qemu))<sup>1</sup>。其在qemu中实现了相关功能，并在论文中提到，根据qemu当前的实现移植到其他hypervisor会很方便。但是其也提供了`vblk  tcmu-runner`用户态守护进程模拟方案

> [!notion] 在hypervisor 中实现 `overlayBD driver`, 和使用独立进程实现的关系就像。nydusd VS nydus in dragonball 一样。

下面是论文中给出的 overlayBD driver IN QEMU 的实现方案:

![[Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment.pdf#page=9&rect=313,553,567,737|Li 等 - DADI Block-Level Image Service for Agile and Elastic Application Deployment, p.9]]

## A.2  EROFS + fscache

在内核支持EROFS filesystem 后，大佬们很快就发现，可以让Hypervisor/Docker 直接以EROFS filesystem mount，替代掉fuse mount，从而避免因fuse 通信带来的性能损失。

![[openanoliswhitepaper.pdf#page=26&rect=84,222,496,444|openanoliswhitepaper, p.26]]
从链接<sup>10</sup> 中可以看到 EROFS + escache 主要用于Runc。那为什么在Rund中作用有限呢？EROFS + escache 的主要作用 是让用户态可以直接挂载EROFS 镜像，并通过fscache 提供缓存。直接在内核侧就能完成镜像内容访问（之前需要通过FUSE转发到nydus）

而在microVM中，EROFS 即便是挂载也是通过 virtiofs 透传到guest中，guest访问肯定要产生fuse请求，退回到hypervisor （用户态）。而像dragonball ，内置了nydus，则可以直接在vmm中处理fuse请求。所以，这条路径下，根本用户到fscache。

## A.3 virtiofs per-inode DAX<sup>2</sup>

前面提到 `virtiofs` + `DAX` 会面临，windows资源不足，出现相互争抢的现象，另外，windows大小也是固定的2M。这样导致小文件，申请windows 就很不合适。

一个windows 2M，占用struct page的大小为:
$$
\frac{2 * 1024  * 1024}{4096} * 64(sizeof(struct \ page)) = 32K
$$

而如果小于32K的文件使用DAX，则在guest中额外使用`32K`的`struct page`元数据，这还不如不用DAX。既省内存，又能避免windows争抢。

所以阿里提出了`per-inode` DAX, 让文件系统可以以DAX 方式mount，但是又能在hypervisor侧选择，让哪些文件访问可以使用DAX功能。

# 参考链接

1. [【PATCH】 block: Add overlaybd read-only format driver](https://lore.kernel.org/all/20260921064440.67131-1-lihuiba@gmail.com/#r)
2. [virtiofs per-inode DAX 介绍](https://developer.aliyun.com/article/863752#1)
3.  [Kata 4.0.0 release: Storage: a modernized block device model](https://github.com/kata-containers/kata-containers/releases#release-4.0.0)
4. [runtime-rs: Add VMDK Block Device Support for Dragonball VMM](https://github.com/kata-containers/kata-containers/pull/14148)
5. [How to Use EROFS Snapshotter with Kata Containers (runtime-rs)](https://github.com/kata-containers/kata-containers/blob/main/docs/how-to/how-to-use-erofs-snapshotter-with-kata.md)
6. [dragonball: add virtio-pmem suppor](https://github.com/kata-containers/kata-containers/pull/14068)
7. [runtime-rs: Add VMDK Block Device Support for Dragonball VMM](https://github.com/kata-containers/kata-containers/pull/14148)
8. [feat: Introduce a uffd-based block device service for virtio-pmem DAX backend](https://github.com/dragonflyoss/nydus/pull/1921 )
9. [【RFC】 dm overlaybd: targets mapping OverlayBD image](https://lore.kernel.org/all/9505927dabc3b6695d62dfe1be371b12f5bdebf7.1684491648.git.durui@linux.alibaba.com/#r)
10. [Possible working mode supported by nydus-snapshotter](https://github.com/containerd/nydus-snapshotter/issues/471)
11. [【PATCH 0/4】 mm: Reduce struct page overhead for FS-DAX pmem](https://lore.kernel.org/all/20260903122128.12264-1-songmuchun@bytedance.com/#r)
12. [CUBE PR : docs: add design proposal for EROFS rootfs support](https://github.com/TencentCloud/CubeSandbox/pull/283)
13. [ CUBE 【RFC】 EROFS rootfs with lazy pulling and shared image layers](https://github.com/TencentCloud/CubeSandbox/issues/1956)
14. [feat(vmm): Introduce zero-copy userfaultfd backend for pmem](https://github.com/cloud-hypervisor/cloud-hypervisor/pull/8239)


# other
1. [link1](https://github.com/superradcompany/microsandbox/pull/548#1)