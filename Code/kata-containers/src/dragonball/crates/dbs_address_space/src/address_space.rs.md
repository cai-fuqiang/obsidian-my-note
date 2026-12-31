
# src/dragonball/crates/dbs_address_space/src/address_space.rs

<!-- code-outline format=1 -->
## dbs_address_space::address_space::AddressSpace · c9756346
- [dbs_address_space::address_space::AddressSpace](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L159-L250) <!-- co-type class --> <!-- co-archive symbol --> ^co-9a5095fe10c78a3e
  - [struct dbs_address_space::address_space::AddressSpace](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L159-L161) <!-- co-type struct --> <!-- co-decl struct AddressSpace 159 161 --> ^co-2f01eac28736fa5e
    - [dbs_address_space::address_space::AddressSpace.state](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L160) <!-- co-type block --> <!-- co-field AddressSpace.state 160 160 --> <!-- co-datatype Arc%3CArcSwap%3CAddressSpaceBase%3E%3E --> ^co-7d9c0319dbd2ffef
      <!-- co-detail -->
      <!-- co-relation https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fcrates%2Fdbs_address_space%2Fsrc%2Faddress_space.rs%23L160 https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fcrates%2Fdbs_address_space%2Fsrc%2Faddress_space.rs%23L15%2DL18 --> L160 内嵌 [[#^co-e3c568dbc95b9309|struct dbs_address_space::address_space::AddressSpaceBase]] · state 的类型定义
      <!-- /co-detail -->
  - [dbs_address_space::address_space::AddressSpace::convert_into_vm_as()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L165-L169) <!-- co-type function --> ^co-eaa6cd0f1ceb1d97
  - [dbs_address_space::address_space::AddressSpace::from_regions()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L181-L187) <!-- co-type function --> ^co-d9745a4152f86866
  - [dbs_address_space::address_space::AddressSpace::insert_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L193-L204) <!-- co-type function --> ^co-92af962c36952be4
  - [dbs_address_space::address_space::AddressSpace::walk_regions()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L210-L215) <!-- co-type function --> ^co-6ed2857a42879a9b
  - [dbs_address_space::address_space::AddressSpace::layout()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L218-L220) <!-- co-type function --> ^co-2a23d3b31918cdf3
  - [dbs_address_space::address_space::AddressSpace::last_addr()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L223-L225) <!-- co-type function --> ^co-e1a3a906165e2613
  - [dbs_address_space::address_space::AddressSpace::is_dax_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L231-L233) <!-- co-type function --> ^co-676464b230532c4f
  - [dbs_address_space::address_space::AddressSpace::prot_flags()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L239-L241) <!-- co-type function --> ^co-8c6f9a0a70c3793e
  - [dbs_address_space::address_space::AddressSpace::numa_node_id()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L247-L249) <!-- co-type function --> ^co-0b825b82110729cf

<!-- code-outline format=1 -->
## dbs_address_space::address_space::AddressSpaceBase · c9756346
- [dbs_address_space::address_space::AddressSpaceBase](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L15-L152) <!-- co-type class --> <!-- co-archive symbol --> ^co-76737e8f7d6e9461
  - [struct dbs_address_space::address_space::AddressSpaceBase](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L15-L18) 描述guest地址空间 <!-- co-type struct --> <!-- co-decl struct AddressSpaceBase 15 18 --> ^co-e3c568dbc95b9309
    <!-- co-detail -->
    `Qemu` 的 `MemoryRegion(mr)`可以重合。所以Qemu 需要`FlatView` 将整个区域平坦化，来确定最终的CPU访问视图。导致Qemu的内存管理较为复杂。

    而`Dragonball`设计则避免了这一点，各个`Mr`可以不连续，但是一定不能重合。而这组Mr的定义就是该数据结构中的:
    **`regions: Vec<Arc<AddressSpaceRegion>>`**

    ***
    另外通过`layout`, 也能得到某个内存区域内的内存类型:
    * OS memory
    * firemware memory
    * device IO address space
    <!-- /co-detail -->
    - [dbs_address_space::address_space::AddressSpaceBase.regions](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L16) 用于描述各个 `Memory Region` <!-- co-type block --> <!-- co-field AddressSpaceBase.regions 16 16 --> <!-- co-datatype Vec%3CArc%3CAddressSpaceRegion%3E%3E --> ^co-894cc4304a91fdd6
      <!-- co-detail -->
      <!-- co-relation https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fcrates%2Fdbs_address_space%2Fsrc%2Faddress_space.rs%23L16 https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fcrates%2Fdbs_address_space%2Fsrc%2Fregion.rs%23L38%2DL64 --> L16 内嵌 [[Code/kata-containers/src/dragonball/crates/dbs_address_space/src/region.rs#^co-827d3793d00f1b9d|struct dbs_address_space::region::AddressSpaceRegion]] · regions 的类型定义
      <!-- /co-detail -->
    - [dbs_address_space::address_space::AddressSpaceBase.layout](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L17) <!-- co-type block --> <!-- co-field AddressSpaceBase.layout 17 17 --> <!-- co-datatype AddressSpaceLayout --> ^co-1c4782b6aedf4ed7
  - [dbs_address_space::address_space::AddressSpaceBase::from_regions()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L31-L50) <!-- co-type function --> ^co-033bb68861b6e5c5
  - [dbs_address_space::address_space::AddressSpaceBase::insert_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L56-L76) <!-- co-type function --> ^co-08aff746117ddeb2
  - [dbs_address_space::address_space::AddressSpaceBase::walk_regions()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L82-L91) <!-- co-type function --> ^co-63b6ee7bc38461c6
  - [dbs_address_space::address_space::AddressSpaceBase::layout()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L94-L96) <!-- co-type function --> ^co-e9343d054e63b179
  - [dbs_address_space::address_space::AddressSpaceBase::last_addr()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L99-L107) <!-- co-type function --> ^co-a8bca5f0478ef439
  - [dbs_address_space::address_space::AddressSpaceBase::is_dax_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L113-L124) <!-- co-type function --> ^co-530c9e6285714b79
  - [dbs_address_space::address_space::AddressSpaceBase::prot_flags()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L130-L138) <!-- co-type function --> ^co-b51cc78f122a81e9
  - [dbs_address_space::address_space::AddressSpaceBase::numa_node_id()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/address_space.rs#L144-L151) <!-- co-type function --> ^co-c3f52ace3698419b

dbs_address_space::region::[[Code/kata-containers/src/dragonball/crates/dbs_address_space/src/region.rs#^co-048833b13caae7f2|AddressSpaceRegion]]