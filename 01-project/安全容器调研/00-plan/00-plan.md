---
share_link: https://share.note.sx/z1g4hene#+SHren1BDc5LbVicflsOcg
share_updated: 2026-11-30T10:36:15+08:00
---
* [x] 🔺 E2B 实现 ✅ 2026-11-30
	* [x] E2B中快照的实现方式，重点关注，存储(可写层) 和内存的backend实现。 ✅ 2026-11-30
	* [x] E2B中镜像只读层实现 ✅ 2026-11-30 
	    *   没有只读层
* [x] 🔺 AgentEnv ✅ 2026-11-30
	* [x] AgentEnv中快照的实现方式，重点关注，存储(可写层) 和内存的backend实现。 ✅ 2026-11-17
	* [x] AgentEnv 中是否有只读层，如果有, 只读层实现? ✅ 2026-11-30
		* 没有只读层
* [x] ⏫ firecracker MicroVM: 主要做实现验证当前方案可行性(暂绕过kata) ✅ 2026-11-30
	* [x] 只读层验证: firecracker virtio-pmem + UFFD + nydusd(erofs images), 并验证加载 ✅ 2026-11-30
		* 暂出一版，初步测试完成。
	* [ ] overlayBD 部署，并与S3对接
	* [ ] 可写层, 内存层对接 overlayBD 
	* [ ] 验证firecracker 快照功能,  主要验证在内存层对接overlayBD后，是否可以产生增量的内存diff.
	* [ ] 将内存diff块diff上传至S3，验证快照恢复
	* 秦正在搞
* [ ] ⏫  整理如果kata支持 AgentEnv,  需要改动哪些组件，工作量
	*  秦正在搞
	* [ ] nydus-snapshotter
	* [ ] nydusd
	* [ ] kata
	* [ ] containerd
	* [ ] kata-agent
* [ ] 🔽  其他
	* DAX 调研
		* [x] 🔽  blobfs + DAX 情况下，在guest中将virtiofs的EROFS metadata + blob挂载，上层EROFS filesystem能否使用 FSDAX ✅ 2026-11-30
			* 目前不考虑使用blobfs，直接使用virtio-pmem DAX  
		* [x] ⏬ 如果要实现 virtiofs + DAX + nydus 按需加载，需要做哪些工作 ✅ 2026-11-30
			* 暂定出一版方案
		* [x] ⏬  [上游关于virtio-pmem struct page占用实际存储优化的讨论以及下一步方向](https://lore.kernel.org/all/20260925054408.10431-1-lance.yang@linux.dev) ✅ 2026-11-30
			* 大致调研完成，初步判断songmuchun 的patch有效；需要进一步测试
	* [ ] agentENV 在快照/模版的需求下，网络如何配置 🔺 ➕ 2026-11-30  
		* [ ] wangfuqiang/diaojiaqing doing 
	* [x] 内存模版实现成ublk , ublk 是否能实现成zero copy。 其是怎么完成虚拟机缓存共享的 ➕ 2026-11-17 ✅ 2026-11-30
		* [ ]  ublk io_uring 的实现➕ 2026-11-17 (suspend)
		* ublk 对于client来说，就是一个块设备，如果大家都访问一个块设备，其共享块设备上的pagecache，但是,  ublkbXXX块设备和blob文件，无法共享pagecache
	* [ ] agentENV ➕ 2026-11-30 
		* [ ] 怎么将 OS-rootfs 和镜像rootfs聚合到一起  🔺 ➕ 2026-11-30
		* [ ] agentENV 中配置文件各个参数作用  🔽 ➕ 2026-11-30
	* [ ] damon/virtio-ballon 原理细节, 调优接口,  以及agentENV 如何配置  ⏫  ➕ 2026-11-30
	* [ ] `virtio-vsock`原理 🔽 ➕ 2026-11-30
	* [ ] kata/containerd/nydus/snapshotter 细节 ➕ 2026-11-30 ⏬  
		* snapshotter 在containerd中的作用，以及如何和containerd/kata-shim 配合
		* snapshotter 是否拉取元数据, 以及如何和nydus 配合
		* kata-shim 的细节（暂无想法)
* [ ]  🔼 重新制定计划，调整任务优先级，优先满足快照功能。
	* 可以暂缓只读层的优化，优先实现可写层设计，以支持块增量。(这样做有好处: 直接将支持增量的块可写层作为最终的产品形态)
	* kata支持VM 级快照
