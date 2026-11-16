# TODO list
1. 什么是OCI

## 参考链接
1. [Kata Containers with virtio-fs-nydus](https://kata-containers.github.io/kata-containers/how-to/how-to-use-virtio-fs-nydus-with-kata/?utm_source=chatgpt.com)
2. [chatGPT : kata vs  NYDUS](https://chatgpt.com/s/t_6ae82d4320048191869a08d05913d266)
3. [DADI: Block-Level Image Service for Agile and Elastic Application Deployment](https://www.usenix.org/system/files/atc20-li-huiba.pdf)
4. [https://lore.kernel.org/all/17c39e1d-2376-c90f-5e87-](https://lore.kernel.org/all/17c39e1d-2376-c90f-5e87-)[ed1982a7cff9@linux.alibaba.com](mailto:ed1982a7cff9@linux.alibaba.com)
5. [EROFS paper](https://www.usenix.org/conference/atc19/presentation/gao)
6. [Nydus 镜像加速之内核演进之路](https://developer.aliyun.com/article/945750#1)
7. [详解 containerd 中的 blockfile snapshotter](https://zhuanlan.zhihu.com/p/696972501)
8. [EROFS Snapshotter](https://containerd.io/docs/2.3/snapshotters/erofs/)
9. [Firecracker -- virtio-pmem](https://github.com/firecracker-microvm/firecracker/blob/main/docs/pmem.md)
10. [Kernel Doc: EROFS](https://www.kernel.org/doc/html/latest/filesystems/erofs.html)
11. [agent: keep EROFS backing mounts outside container bundles](https://github.com/kata-containers/kata-containers/pull/13756/changes/e7d33b4aa1241bd1511a6141e565cfed929de23c)
12. [erofs: iomap support for uncompressed cases](https://lore.kernel.org/all/20210805003601.183063-1-hsiangkao@linux.alibaba.com/)
13. [Kata Containers DocsKata Containers with virtio-fs-nydus](https://kata-containers.github.io/kata-containers/how-to/how-to-use-virtio-fs-nydus-with-kata/?utm_source=chatgpt.com#debug-logging)
14. [【PATCH】erofs: remove fscache backend entirely](https://lkml.iu.edu/2606.2/08136.html?utm_source=chatgpt.com)
15. [# Nydus EROFS fscache user guide](https://github.com/dragonflyoss/nydus/blob/v2.1.0/docs/nydus-fscache.md)
16. [runtime-rs: Add VMDK Block Device Support for Dragonball VMM](https://github.com/kata-containers/kata-containers/pull/14148)
17. [周权伟、吴超-RunD 过去、现在、未来演讲.pdf](https://www.sgpjbg.com/baogao/129197.html#1)
18. [【WIP】 runtime-rs: support nydus v6 as rootfs of container- #8252](https://github.com/kata-containers/kata-containers/pull/8252)

[【PATCH 0/4】mm: Reduce struct page overhead for FS-DAX pmem](https://lwn.net/ml/all/20260903122128.12264-1-songmuchun@bytedance.com/)

19. [dragonball: add virtio-pmem suppor](https://github.com/kata-containers/kata-containers/pull/14068)
20. [Kata Containers 4.0: the runtime rewritten in Rust — what changes inside](https://tempus.build/en/blog/kata-containers-4-runtime-rs/)
21. [Kata 4.0.0 release: Storage: a modernized block device model](https://github.com/kata-containers/kata-containers/releases#release-4.0.0)
22. [《containerd 系列》一文了解 containerd 中的 snapshot](https://zhuanlan.zhihu.com/p/693687096)

[virtiofs per-inode DAX 介绍](https://developer.aliyun.com/article/863752#1)
[Paper : TrEnv: Transparently Share Serverless Execution Environments Across Different Functions and Nodes](https://arxiv.org/html/2509.09525v1#bib.bib50#6)




[沙箱运行时一代与二代的差异](https://help.aliyun.com/zh/agent-sandbox/runtime-gen1-vs-gen2)




老论文:
[In search of the ideal storage configuration for docker containers](https://ieeexplore.ieee.org/document/8064124)

# snapshotter

1. [Possible working mode supported by nydus-snapshotter](https://github.com/containerd/nydus-snapshotter/issues/471)
2. [Support host sharing and guest pulling for Confidential Container image management](https://github.com/containerd/nydus-snapshotter/pull/530)

# kata doc
1. [Kata Containers with virtio-fs-nydus](https://github.com/kata-containers/kata-containers/blob/main/docs/how-to/how-to-use-virtio-fs-nydus-with-kata.md)

# containerd
1. [github ISSUE EROFS Support and Improvements](https://github.com/containerd/containerd/issues/11340)
# 内存模版
* [GITHUB ISSUE: runtime-rs Dragonball VM template cannot save image-backed PCI virtio-blk state](https://github.com/kata-containers/kata-containers/issues/13872) -- 最新问题
* [GITHUB PR:  runtime-rs: Harden Dragonball VM template creation and restore](https://github.com/kata-containers/kata-containers/pull/13786) -- 功能增强
* [GITHUB PR: dragonball: Support VM template save and restore on x86](https://github.com/kata-containers/kata-containers/pull/13366) -- 
	* `2026.07.14 commit `
	* `2026.08.17 merge`
* [GITHUB ISSUE: how to use vm template in runtime-rs along with dragonball?](https://github.com/kata-containers/kata-containers/issues/5725) -- `2022.11.23` 还不支持