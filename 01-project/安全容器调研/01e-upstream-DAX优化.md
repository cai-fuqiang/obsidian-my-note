---
share_link: https://share.note.sx/ni547p3f#TagBmgRf3nnakjYXy71MSg
share_updated: 2026-11-25T10:29:46+08:00
---
# background

* **virtio-pmem**
  `virtio-pmem` 是一个**半虚拟化的持久内存设备**。能让Guest以内存的访问方式，访问Host上的backend file（非 IO request)。其在MicroVM中的核心作用是，可以让Guest 使用 FSDAX, 从而绕过Guest pagecache，直接使用Host Pagecache。从而节省内存。
  而`MicroVM` 有共享的只读镜像层，所以在高密的场景下，使用该技术会节省不少内存成本。
* **page metadata**
  我们知道，对于每个 `PFN`来说，都有一个对应的`struct page` 描述该页框的状态, 我们将这个`struct page`称之为 **page metadata** 。
  `struct page`虽然使用了`union` 尽量压缩其空间。但是仍然不小。我们来计算下一定大小的`virtio-pmem`, 需要申请多少元数据 (假设页框是4K大小)
  $$
   \frac{total\_size}{4096} * sizeof(struct \ page)
   $$
  假设
	* `MicroVM` 使用 `3G` 镜像(在 AI agent 强化训练场景很常见)。
	* `sizeof(struct page)` = 64
	我们来看一个`MicroVM`，因新增`virtio-pmem`而产生额外的page 元数据大小: $\frac{4G}{4K}*64=48M$，当microVM内存为1G时，比例是`4%`, 而`2G`时, 比例时`2%`。这个占用比例已经很夸张了。这还没有考虑大镜像。

另外，我们必须考虑，如果环境中单个计算节点中，`MicroVM` 镜像共享率很低, **会和使用`virtio-pmem + DAX`省内存的初衷==背道而驰==**。

所以，目前业内对于`virtio-pmem + DAX` 的使用还是偏保守。deepseek 工程师在`[2]`中回复:

> [!quote] 
> For now, we enable virtio-pmem only for moderately sized, frequently
used read-only images, where there is more opportunity to share the
same host page cache across sandboxes, as Gao pointed out.

**其只在==大小适中, 经常使用==的镜像上使用 virtio-pmem**

***

基于这个痛点，字节跳动工程师 **Song Muchun** 大佬，做了一版按需申请元数据的方案（link`[1]`)。

# 实现

## 当前实现
我们以 **Sparse memory model** 为例:

![[DAX-no-on-demand-metadata.excalidraw|600]]
`virtio-pmem`的共享内存地址空间位于该PCI 设备的某个`BAR`空间, 内核会在下面路径为其创建:
* 该地址空间`VA<->PA`映射;
* 该地址空间的所对应的 `struct page`元数据初始化;
* `struct page`元数据`VA->PA`映射(单指`sparse memory model`);

内核子系统可以通过`pfn_to_page()` 获取 某个`PFN`对应的 `struct page` 的虚拟地址。具体原理简述如下:
在`sparse memory model` 下，整个物理地址空间的元数据的虚拟地址空间被映射到一块连续的虚拟地址空间(`vmemmap`指针指向这段连续的虚拟地址空间的起始地址)。而该虚拟地址空间和元数据所在的物理页的映射是按需建立的。这样做的好处是，我们可以很方便的处理物理地址空间的空洞问题还有内存热插拔。

而`virtio-pmem` 则在 设备初始化时，通过`pmem_attach_disk()->devm_memremap_pages()`  做上面的这些事情。

## 进一步思考优化方向

如何减少`struct page`, 占用呢？按照 **Song MuChun** 大佬之前的优化方向:  <mark style="background:#b1ffff">前期尽可能共享，后面COW</mark>。

所以，需要关注的一个点是，`virtio-pmem`地址空间所对应的struct page，在什么时候，会修改。我们结合virtio-pmem的使用场景和特点来看 :

***

**_virtio-pmem 的block属性和kernel内存管理几乎无交互_**

`virtio-pmem` 的使用方式，就不会和内存管理子系统牵扯太多:

**virtio-pmem提供的设备实际上是一个block设备，其产生的物理内存区间的ZONE为 ==ZONE_DEVICE==, 该类型的物理页不参与很多内存管理很多功能，例如==匿名页和pagecache的分配==(当然没有分配就没有回收)，迁移，ksm等等,**  所以理论上内存管理的主要路径不会去修改 `struct page`。

**_virtio-pmem + DAX 作为block设备来说，其只有`mmap()`场景会修改`struct page`_**:

作为块设备来说，一般有几种方式和块设备交互:
* 以文件系统为入口交互:
	* `read()`, `write()`
	* `mmap()`
* 以块作为入口交互:
	* `submit_bio()`

而`DAX` 子系统则可以做到，只有`mmap()` 会修改`struct page`, 而其他的场景不会 ! 而且根据链接`[3]`中:

> [!quote] 
> Yes. We mount read-only rootfs images over virtio-pmem and FS-DAX. Most
> file access goes through normal read/write. **mmap** is only used for loading 
> binaries and shared libraries at startup, which is **a small part of the image**.

`mmap()` 只是MicroVM io请求中的很小的一部分。

于是...
## 按需申请struct page metadata

整个实现逻辑非常简单，在`pmem` 初始化时，alloc 一个page 并填充到`pgmap->vmemmap_shared_page`, 并让后续的`devm_memremap_pages()`, 将所有元数据的VA都映射到这个物理页。 如下图:

![[DAX-on-demand-metadata-COW-initial.excalidraw|600]]

而在 `dax_fault_iter()` 的相关流程中(也就是`mmap()`后，访问某个VA触发`do_fault()`的后续流程)，按需申请新的物理页，用于存储`struct page`元数据。

![[DAX-on-demand-metadata-COW-trigger.excalidraw|600]]
申请物理页，需要在 `init_mm.pgd` 的页表链中，对新创建的元数据页建立映射。从而完成按需申请的需求。

> [!success] 现在的内核修改`init_mm`就可以完成对所有进程的内核空间映射的修改，真的方便！

# 下一步畅想

 来自链接`[1]`
> [!quote] 
> A natural follow-up is to make this optimization reversible. Once a DAX
entry is removed from the address_space, and after all mappings, references
and pins that require private metadata are gone, the corresponding vmemmap
page could be remapped back to the shared read-only vmemmap page and the
private metadata page could be freed. With that, the guest-side struct page
overhead would track the live DAX working set rather than the full advertised
pmem device size.

大概的意思是，可以在 释放了对`struct page`的相关引用后, 可以将这个page 释放！如果能实现成这样，这个方案比较完美了。

<!--
# 附录

probe流程:
```cpp
pmem_attach_disk
=> 
```

路径:
```cpp
devm_memremap_pages
=> memremap_pages
   => pagemap_range
      => add_pages
         => __add_pages
            =>  sparse_add_section

sparse_add_section
=> 
```
-->

# 参考链接

## 重点
1. [【PATCH 0/4】 mm: Reduce struct page overhead for FS-DAX pmem](https://lore-kernel.gnuweeb.org/nvdimm/20260903122128.12264-1-songmuchun@bytedance.com/#r)
2. [Re: 【FYI】 DAMON and virtio-balloon in DeepSeek's DSec paper](https://lore.kernel.org/all/20260929123241.1408414-1-huang-jl@deepseek.com/)
3. [Re: 【PATCH 3/4】 mm: add shared read-only vmemmap support for FS-DAX](https://lore-kernel.gnuweeb.org/nvdimm/20261029030511.12004-1-trilith.zheng@gmail.com/)
##  HVO
1. [【PATCH v2 00/69】 mm: Generalize HVO for HugeTLB and device DAX](https://lore.kernel.org/all/20260513130542.35604-1-songmuchun@bytedance.com/#r)
2. [【PATCH v3 0/5】 mm: Simplify device DAX vmemmap optimization plumbing](https://lore.kernel.org/all/20261107043122.25650-1-songmuchun@bytedance.com/#r)
3. [【 PATCH v3 00/11】 mm: Unify memmap initialization for compound pages](https://lore.kernel.org/all/20261120100856.16929-1-songmuchun@bytedance.com/#r)
4. [chatgpt 关于整个系列补丁的描述](https://lore.kernel.org/all/20261107043122.25650-1-songmuchun@bytedance.com/)