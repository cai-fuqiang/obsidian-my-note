# src/dragonball/src/address_space_manager.rs

<!-- code-outline format=1 -->
## AddressSpaceMgr · c9756346
- [dragonball::address_space_manager::AddressSpaceMgr](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L308-L987) <!-- co-type class --> ^co-e1ef74beec48d799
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
    - [regions = Vec::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/address_space_manager.rs#L861) 定义一个`Vec` 用来保存各个 Region的元数据 <!-- co-type block --> <!-- co-status draft --> ^co-3e398dd121cc
      <!-- co-detail -->
      这里的元数据信息即:
      `GuestMemoryRegionState`

      包含:`{guest_addr, region_size, file_offset}`

      通过这个三元组可以描述`MemSlot`以及，该`MemSlot` 数据部分（内存数据）在文件中的位置。

      > [!todo]
      > 整理到 `GuestMemoryRegionState`
      <!-- /co-detail -->
