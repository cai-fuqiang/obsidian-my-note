* [ ] 🔺 E2B 实现
	* [ ] E2B中快照的实现方式，重点关注，存储(可写层) 和内存的backend实现。
	* [ ] E2B中镜像只读层实现
* [ ] 🔺 AgentEnv
	* [x] AgentEnv中快照的实现方式，重点关注，存储(可写层) 和内存的backend实现。 ✅ 2026-11-17
	* [ ] AgentEnv 中是否有只读层，如果有, 只读层实现?
* [ ] ⏫ firecracker MicroVM: 主要做实现验证当前方案可行性(暂绕过kata)
	* [ ] 只读层验证: firecracker virtio-pmem + UFFD + nydusd(erofs images), 并验证加载
	* [ ] overlayBD 部署，并与S3对接
	* [ ] 可写层, 内存层对接 overlayBD 
	* [ ] 验证firecracker 快照功能,  主要验证在内存层对接overlayBD后，是否可以产生增量的内存diff.
	* [ ] 将内存diff块diff上传至S3，验证快照恢复
* [ ] ⏫  整理如果kata支持 AgentEnv,  需要改动哪些组件，工作量
	* [ ] nydus-snapshotter
	* [ ] nydusd
	* [ ] kata
	* [ ] containerd
	* [ ] kata-agent
* [ ] 🔽  其他
	* DAX 调研
		* [ ] 🔽  blobfs + DAX 情况下，在guest中将virtiofs的EROFS metadata + blob挂载，上层EROFS filesystem能否使用 FSDAX
		* [ ] ⏬ 如果要实现 virtiofs + DAX + nydus 按需加载，需要做哪些工作
		* [ ] ⏬  [上游关于virtio-pmem struct page占用实际存储优化的讨论以及下一步方向](https://lore.kernel.org/all/20260925054408.10431-1-lance.yang@linux.dev)
* [ ]  🔼 重新制定计划，调整任务优先级，优先满足快照功能。
	* 可以暂缓只读层的优化，优先实现可写层设计，以支持块增量。(这样做有好处: 直接将支持增量的块可写层作为最终的产品形态)
	* kata支持VM 级快照