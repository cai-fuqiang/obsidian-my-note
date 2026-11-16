# 参考链接
1. [docs: add a how-to to help users to run DAX](https://github.com/kata-containers/kata-containers/pull/4648)
2. [Nydus support for bypassing guest cache with DAX](https://github.com/dragonflyoss/nydus/issues/810)
	* [高翔提到了 blobfs的使用](https://github.com/dragonflyoss/nydus/issues/810#issuecomment-1287593809), 并提到:
		* nydus blob passthrough + EROFS DAX 已经在阿里云生产环境中使用，Nydus blob passthough + EROFS dax 性能很好（在处理超过70000个文件的小文件工作负载)原始virtiofs DAX 耗时30s，而Nydus blob passthough + EROFS DAX 则需要6s
		* virtio-pmem + EROFS DAX 性能接近原生内核
3. 