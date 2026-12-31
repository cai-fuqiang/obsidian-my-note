# vm-memory/src/mmap/mod.rs

<!-- code-outline format=1 -->
## vm_memory::mmap::GuestRegionMmap · 4517e647
- [vm_memory::mmap::GuestRegionMmap](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L57-L180) <!-- co-type class --> <!-- co-archive symbol --> ^co-1bd67bf3fff757f9
  - [struct vm_memory::mmap::GuestRegionMmap](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L57-L60) <!-- co-type struct --> <!-- co-decl struct GuestRegionMmap 57 60 --> ^co-8da98e5cc90bfaf2
    - [vm_memory::mmap::GuestRegionMmap.mapping](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L58) <!-- co-type block --> <!-- co-field GuestRegionMmap.mapping 58 58 --> <!-- co-datatype Arc%3CMmapRegion%3CB%3E%3E --> ^co-47989542a86d62e1
      <!-- co-detail -->
      <!-- co-relation https%3A%2F%2Fgithub.com%2Frust%2Dvmm%2Frust%2Dvmm%2Fblob%2F4517e647207e62f87271e76b9faaf7aac2d6d49a%2Fvm%2Dmemory%2Fsrc%2Fmmap%2Fmod.rs%23L58 https%3A%2F%2Fgithub.com%2Frust%2Dvmm%2Frust%2Dvmm%2Fblob%2F4517e647207e62f87271e76b9faaf7aac2d6d49a%2Fvm%2Dmemory%2Fsrc%2Fmmap%2Fxen.rs%23L144%2DL152 --> L58 内嵌 [[Code/rust-vmm/vm-memory/src/mmap/xen.rs#^co-4624516ad41cb9ae|struct vm_memory::mmap::xen::MmapRegion]] · mapping 的类型定义
      <!-- /co-detail -->
    - [vm_memory::mmap::GuestRegionMmap.guest_base](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L59) <!-- co-type block --> <!-- co-field GuestRegionMmap.guest_base 59 59 --> <!-- co-datatype GuestAddress --> ^co-d9bce406691d026a
  - [<vm_memory::mmap::GuestRegionMmap as Deref>::Target](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L63) <!-- co-type block --> ^co-e29efd9dc376b886
  - [<vm_memory::mmap::GuestRegionMmap as Deref>::deref()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L65-L67) <!-- co-type function --> ^co-05b09c440701bd87
  - [vm_memory::mmap::GuestRegionMmap::new()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L74-L76) <!-- co-type function --> ^co-f01c5064b29b0b42
  - [vm_memory::mmap::GuestRegionMmap::with_arc()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L79-L87) <!-- co-type function --> ^co-26c9e454ca294424
  - [vm_memory::mmap::GuestRegionMmap::get_mmap()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L95-L97) <!-- co-type function --> ^co-bd541e82ef48697d
  - [vm_memory::mmap::GuestRegionMmap::from_range()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L103-L115) <!-- co-type function --> ^co-812f1c9050820594
  - [vm_memory::mmap::GuestRegionMmap::from_range()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L122-L131) <!-- co-type function --> ^co-b10d9b8bffceede5
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::B](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L135) <!-- co-type block --> ^co-14a2e01383c94d56
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::len()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L137-L139) <!-- co-type function --> ^co-730c3a6df3720b2b
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::start_addr()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L141-L143) <!-- co-type function --> ^co-0105be24c5e0a659
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::bitmap()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L145-L147) <!-- co-type function --> ^co-5cd823a632908563
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::get_host_address()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L149-L159) <!-- co-type function --> ^co-5b901475559d6a05
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::file_offset()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L161-L163) <!-- co-type function --> ^co-d26a4a90dc605b44
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::get_slice()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L165-L172) <!-- co-type function --> ^co-16daf8c41e46db2a
  - [<vm_memory::mmap::GuestRegionMmap as GuestMemoryRegion>::is_hugetlbfs()](https://github.com/rust-vmm/rust-vmm/blob/4517e647207e62f87271e76b9faaf7aac2d6d49a/vm-memory/src/mmap/mod.rs#L175-L177) <!-- co-type function --> ^co-5971952a90af658e
