
> [!note] agentENV 并没有在虚拟机内部实现读写分离<sup>1</sup>

![[agentENV architecture.png]]

从上面实现来看, 有overlayBD 直接提供rw的ublk 设备文件。guest中只有一个读写的系统盘 `/dev/vda`, 而`extra ublk device` 则提供数据盘的功能。

> [!summary] 所以, agentENV 需要 `DAMON` + `virtio-ballon`回收guest 内存，以实现高密。

> [!notion] 不过按照Dsec的实现，其在这一层做了优化
> * 增加了virtio-pmem + DAX 的只读层，可以让Guest实现缓存共享。（不过在<sup>2</sup>中其提到,  Dsec在搞只读层镜像时，其选了一些这些MicroVM共用度高的部分做了只读层，以避免virtio-pmem dax带来的元数据损耗)
> * 只读层镜像采用EROFS images layer，而并非overlayBD layer，以避免镜像的格式转换。
# 参考链接
1. [AgentENV Doc: AgentENV Architecture](https://kvcache-ai.github.io/AgentENV/latest/internals/architecture.html#agentenv-architecture)
2.  [上游关于virtio-pmem struct page占用实际存储优化的讨论以及下一步方向](https://lore.kernel.org/all/20260925054408.10431-1-lance.yang@linux.dev)