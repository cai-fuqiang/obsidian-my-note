# src/dragonball/src/address_space_manager.rs

<!-- code-outline format=1 -->
## AddressSpaceMgr · c9756346
- [dragonball::address_space_manager::AddressSpaceMgr](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L308-L987) <!-- co-type class --> ^co-e1ef74beec48d799
  - [struct dragonball::address_space_manager::AddressSpaceMgr](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L308-L315) <!-- co-type struct --> <!-- co-decl struct AddressSpaceMgr 308 315 --> ^co-7f840da2c083fb5d
    - [dragonball::address_space_manager::AddressSpaceMgr.address_space](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L309) <!-- co-type block --> <!-- co-field AddressSpaceMgr.address_space 309 309 --> <!-- co-datatype Option%3CAddressSpace%3E --> ^co-4bb8661e0097bda0
      <!-- co-detail -->
      <!-- co-relation https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fsrc%2Faddress_space_manager.rs%23L309 https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fcrates%2Fdbs_address_space%2Fsrc%2Faddress_space.rs%23L159%2DL161 --> L309 内嵌 [[Code/kata-containers/src/dragonball/crates/dbs_address_space/src/address_space.rs#^co-2f01eac28736fa5e|struct dbs_address_space::address_space::AddressSpace]] · address_space 的类型定义
      <!-- /co-detail -->
    - [dragonball::address_space_manager::AddressSpaceMgr.vm_as](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L310) <!-- co-type block --> <!-- co-field AddressSpaceMgr.vm_as 310 310 --> <!-- co-datatype Option%3CGuestAddressSpaceImpl%3E --> ^co-be1a5aebc381a080
    - [dragonball::address_space_manager::AddressSpaceMgr.base_to_slot](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L311) <!-- co-type block --> <!-- co-field AddressSpaceMgr.base_to_slot 311 311 --> <!-- co-datatype Arc%3CMutex%3CHashMap%3Cu64%2C%20u32%3E%3E%3E --> ^co-ef28b6c91ff959a5
    - [dragonball::address_space_manager::AddressSpaceMgr.prealloc_handlers](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L312) <!-- co-type block --> <!-- co-field AddressSpaceMgr.prealloc_handlers 312 312 --> <!-- co-datatype Vec%3Cthread%3A%3AJoinHandle%3C()%3E%3E --> ^co-85ce34db17275285
    - [dragonball::address_space_manager::AddressSpaceMgr.prealloc_exit](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L313) <!-- co-type block --> <!-- co-field AddressSpaceMgr.prealloc_exit 313 313 --> <!-- co-datatype Arc%3CAtomicBool%3E --> ^co-b0d990358caaec8c
    - [dragonball::address_space_manager::AddressSpaceMgr.numa_nodes](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L314) <!-- co-type block --> <!-- co-field AddressSpaceMgr.numa_nodes 314 314 --> <!-- co-datatype BTreeMap%3Cu32%2C%20NumaNode%3E --> ^co-de62bc7e5aa47f75
  - [dragonball::address_space_manager::AddressSpaceMgr::is_initialized()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L319-L321) <!-- co-type function --> ^co-bf45564765b6dc29
  - [dragonball::address_space_manager::AddressSpaceMgr::address_space()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L324-L326) <!-- co-type function --> ^co-c76ad8bca90cd129
  - [dragonball::address_space_manager::AddressSpaceMgr::vm_memory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L329-L331) <!-- co-type function --> ^co-deb1ac958ae5a1c2
  - [dragonball::address_space_manager::AddressSpaceMgr::create_address_space()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L337-L442) <!-- co-type function --> ^co-0354c1840e15bda3
  - [dragonball::address_space_manager::AddressSpaceMgr::create_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L445-L478) <!-- co-type function --> ^co-c5809a754dbfc4b0
  - [dragonball::address_space_manager::AddressSpaceMgr::map_to_kvm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L480-L565) <!-- co-type function --> ^co-2201a7fae496d628
  - [dragonball::address_space_manager::AddressSpaceMgr::create_mmap_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L568-L630) <!-- co-type function --> ^co-b8270f5dd7974894
  - [dragonball::address_space_manager::AddressSpaceMgr::configure_anon_mem()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L632-L641) <!-- co-type function --> ^co-95fcd886796bd131
  - [dragonball::address_space_manager::AddressSpaceMgr::configure_numa()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L643-L664) <!-- co-type function --> ^co-0dd7cefd153c6a00
  - [dragonball::address_space_manager::AddressSpaceMgr::configure_thp_and_prealloc()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L669-L748) <!-- co-type function --> ^co-71318bcb19df4760
  - [dragonball::address_space_manager::AddressSpaceMgr::get_address_space()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L751-L753) <!-- co-type function --> ^co-559d457f8783e2bd
  - [dragonball::address_space_manager::AddressSpaceMgr::get_vm_as()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L757-L759) <!-- co-type function --> ^co-5986958930e97d0b
  - [dragonball::address_space_manager::AddressSpaceMgr::get_base_to_slot_map()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L762-L764) <!-- co-type function --> ^co-7380e11b59359c27
  - [dragonball::address_space_manager::AddressSpaceMgr::get_numa_nodes()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L767-L769) <!-- co-type function --> ^co-057dde2c67b5d3d5
  - [dragonball::address_space_manager::AddressSpaceMgr::insert_into_numa_nodes()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L772-L784) <!-- co-type function --> ^co-2f01d2196468af1e
  - [dragonball::address_space_manager::AddressSpaceMgr::get_layout()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L787-L792) <!-- co-type function --> ^co-17f95e22ac25bf81
  - [dragonball::address_space_manager::AddressSpaceMgr::wait_prealloc()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L797-L808) <!-- co-type function --> ^co-68eb2b02527df79a
  - [<dragonball::address_space_manager::AddressSpaceMgr as dbs_snapshot::Persist>::State](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L839) <!-- co-type block --> ^co-7b9fb9b7d56b65ba
  - [<dragonball::address_space_manager::AddressSpaceMgr as dbs_snapshot::Persist>::SaveArgs](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L840) <!-- co-type block --> ^co-be6714ad9a96b2d2
  - [<dragonball::address_space_manager::AddressSpaceMgr as dbs_snapshot::Persist>::RestoreArgs](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L841) <!-- co-type block --> ^co-7f2704660a2baa52
  - [<dragonball::address_space_manager::AddressSpaceMgr as dbs_snapshot::Persist>::Error](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L842) <!-- co-type block --> ^co-f9994a22c8cc3141
  - [<dragonball::address_space_manager::AddressSpaceMgr as dbs_snapshot::Persist>::restore_state()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L886-L972) <!-- co-type function --> ^co-7f37790812821c78
  - [<dragonball::address_space_manager::AddressSpaceMgr as Default>::default()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L977-L986) <!-- co-type function --> ^co-13a62d0a701ad2a4
  - [<dragonball::address_space_manager::AddressSpaceMgr as dbs_snapshot::Persist>::save_state()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L848-L879) <!-- co-type function --> ^co-25064be56fac
    - [获取 guard](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L849-L852) <!-- co-type block --> ^co-cc345f9f6b18
      <!-- co-detail -->
      `AddressSpaceMgr::vm_as`的类型为`Option<GuestAddressSpaceImpl>`

      而`GuestAddressSpaceImpl` 类型为

      **GuestAddressSpaceImpl**

      ```rust
      pub type GuestAddressSpaceImpl = GuestMemoryAtomic<GuestMemoryMmap>;
      ```
      `GuestMemoryAtomic`可以先不用看和`Arc`相关，我们先主要关注后面的类型`GuestMemoryMmap`

      ```rust
      pub type GuestMemoryMmap<B = ()> = GuestRegionCollection<GuestRegionMmap<B>>;
      ```
      * `<B = ()>`表示，如果其不指定类型，则定义B为 `()`类型.

      **GuestRegioonCollection**
      ```rust
      pub struct GuestRegionCollection<R> {
          regions: Vec<Arc<R>>,
      }
      ```
      **GuestRegionMmap**
      ```
      pub struct GuestRegionMmap<B = ()> {
          mapping: MmapRegion<B>,
          guest_base: GuestAddress,
      }
      ```
      **MmapRegion**
      ```
      pub struct MmapRegion<B = ()> {
          addr: *mut u8,
          size: usize,
          bitmap: B,
          file_offset: Option<FileOffset>,
          prot: i32,
          flags: i32,
          owned: bool,
          hugetlbfs: Option<bool>,
      }
      ```

      所以最初的B，实际上是针对`MmapRegion::bitmap`的泛型。

      > [!summary] 那不考虑`Arc`，实际上该类型为Vec<{guest_base, MemoryRegion}> 实际上，是描述每个`MemSlot`的 `Vec`
      <!-- /co-detail -->
      - [L852](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L852) <!-- co-type block --> <!-- co-status draft --> ^co-142e0e5cf99d
        <!-- co-detail -->
        ```rust
        impl<M: GuestMemory> GuestAddressSpace for GuestMemoryAtomic<M> {
            type T = GuestMemoryLoadGuard<M>;
            type M = M;

            fn memory(&self) -> Self::T {
                GuestMemoryLoadGuard { guard: self.load() }
            }
        }
        ```
        * `impl<M: GuestMemory> GuestAddressSpace for GuestMemoryAtomic<M>`
          + impl<M: GuestMemory>： 约束泛型M，类型为 `GuestMemory`
          + impl A for B: 
            + A : 实现什么Trait
            + B : 为哪个类型实现
          
          好我们总结下 为 `GuestMemoryAtomic<M>`实现Trait `GuestAddressSpace`, 其中M泛型约束为 `GuestMemory`
        <!-- /co-detail -->
    - [file.seek(0)](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L857-L858) 将memory file offset重新设置为0 <!-- co-type block --> ^co-8dfcdc0ec3c3
    - [file.set_len(0)](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L859) 清空文件，使记录的偏移与本次写入一致。 <!-- co-type block --> ^co-mem-truncate
    - [regions = Vec::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L861) 定义一个`Vec` 用来保存各个 Region的元数据 <!-- co-type block --> <!-- co-status draft --> ^co-3e398dd121cc
      <!-- co-detail -->
      这里的元数据信息即:
      `GuestMemoryRegionState`

      包含:`{guest_addr, region_size, file_offset}`

      通过这个三元组可以描述`MemSlot`以及，该`MemSlot` 数据部分（内存数据）在文件中的位置。

      > [!todo]
      > 整理到 `GuestMemoryRegionState`
      <!-- /co-detail -->
    - [逐个写入内存区域](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L863-L876) 按每个 region 的完整长度写入，并记录客户机地址、长度和文件偏移。 <!-- co-type block --> ^co-mem-regions
