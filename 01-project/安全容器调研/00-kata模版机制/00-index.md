# kata template
## kata模版现存问题 
* `kata template factory` 不支持稀疏文件，在 template 内存规格较大，且内存规格较多时，会占用大量内存;
* 目前kata不支持对模版的版本管理;

> [!danger]  这两个问题，将直接导致线上模版功能不可用;

**_上述文问题解决方法_**
* 内存占用过高
	* 支持稀疏文件，减少不必要的内存损耗;
	* 支持针对大于某个内存规格的pod，进行内存热插拔 的方式减少`template`副本
	* 支持针对某些规格，将`template file`存储到硬盘
* kata 不支持模版版本管理
	*  使用一套机制可以让kata完成对不同的模版版本进行管理;
	* 首先，不同的版本的模版使用不同的目录，举例:
		* `/run/vc/vm/template-pool/001`
		* `/run/vc/vm/template-pool/002`
	* 其次，增加一个`current`目录，kata 模版启动时，只在`current`查找模版
	* 增加机制，支持回收老的模版文件