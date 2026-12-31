# src/dragonball/crates/dbs_address_space/src/region.rs

<!-- code-outline format=1 -->
## struct AddressSpaceRegionType · c9756346
- [AddressSpaceRegionType](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L16-L34) <!-- co-type struct --> <!-- co-decl struct AddressSpaceRegionType 16 34 --> ^co-e75d1e9a09c60e63
dbs_address_space::layout::[[Code/kata-containers/src/dragonball/crates/dbs_address_space/src/layout.rs#^co-9de9e3fc332c71d7|AddressSpaceLayout]]

<!-- code-outline format=1 -->
## dbs_address_space::region::AddressSpaceRegion · c9756346
- [dbs_address_space::region::AddressSpaceRegion](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L38-L417) 一段Address Space 的属性描述 <!-- co-type class --> <!-- co-archive symbol --> ^co-048833b13caae7f2
  - [struct dbs_address_space::region::AddressSpaceRegion](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L38-L64) <!-- co-type struct --> <!-- co-decl struct AddressSpaceRegion 38 64 --> ^co-827d3793d00f1b9d
    - [dbs_address_space::region::AddressSpaceRegion.ty](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L40) 表明该region 是哪种内存类型 <!-- co-type block --> <!-- co-field AddressSpaceRegion.ty 40 40 --> <!-- co-datatype AddressSpaceRegionType --> ^co-0ce336fd2cf8a9a1
      <!-- co-detail -->
      <!-- co-relation https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fcrates%2Fdbs_address_space%2Fsrc%2Fregion.rs%23L40 https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fcrates%2Fdbs_address_space%2Fsrc%2Fregion.rs%23L25%2DL34 --> L40 内嵌 [[#^co-e75d1e9a09c60e63|AddressSpaceRegionType]] · ty 的类型定义
      <!-- /co-detail -->
    - [dbs_address_space::region::AddressSpaceRegion.base](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L42) GPA <!-- co-type block --> <!-- co-field AddressSpaceRegion.base 42 42 --> <!-- co-datatype GuestAddress --> ^co-0a05c13e8336b35f
    - [dbs_address_space::region::AddressSpaceRegion.size](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L44) <!-- co-type block --> <!-- co-field AddressSpaceRegion.size 44 44 --> <!-- co-datatype GuestUsize --> ^co-13957a05d81a416f
    - [dbs_address_space::region::AddressSpaceRegion.host_numa_node_id](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L46) 该内存区域所在的Numa <!-- co-type block --> <!-- co-field AddressSpaceRegion.host_numa_node_id 46 46 --> <!-- co-datatype Option%3Cu32%3E --> ^co-aa56ca740ecb92ca
      <!-- co-detail -->
      > [!note]请注意，该成员类型为 `Option<i32>`
      <!-- /co-detail -->
    - [dbs_address_space::region::AddressSpaceRegion.file_offset](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L49) <!-- co-type block --> <!-- co-field AddressSpaceRegion.file_offset 49 49 --> <!-- co-datatype Option%3CFileOffset%3E --> ^co-510e98f42fd77fd2
    - [dbs_address_space::region::AddressSpaceRegion.perm_flags](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L51) <!-- co-type block --> <!-- co-field AddressSpaceRegion.perm_flags 51 51 --> <!-- co-datatype i32 --> <!-- co-status todo --> ^co-386e350fb357579e
    - [dbs_address_space::region::AddressSpaceRegion.prot_flags](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L53) <!-- co-type block --> <!-- co-field AddressSpaceRegion.prot_flags 53 53 --> <!-- co-datatype i32 --> <!-- co-status todo --> ^co-b8665ebf4b41c633
    - [dbs_address_space::region::AddressSpaceRegion.is_hugepage](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L57) <!-- co-type block --> <!-- co-field AddressSpaceRegion.is_hugepage 57 57 --> <!-- co-datatype bool --> ^co-cd8f827815395d4e
    - [dbs_address_space::region::AddressSpaceRegion.is_hotplug](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L59) <!-- co-type block --> <!-- co-field AddressSpaceRegion.is_hotplug 59 59 --> <!-- co-datatype bool --> ^co-a80e5057bb516a4f
    - [dbs_address_space::region::AddressSpaceRegion.is_anon](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L63) <!-- co-type block --> <!-- co-field AddressSpaceRegion.is_anon 63 63 --> <!-- co-datatype bool --> ^co-14cb2acfe089b2ce
  - [dbs_address_space::region::AddressSpaceRegion::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L69-L82) <!-- co-type function --> ^co-b24b1fb3c3a0fe10
  - [dbs_address_space::region::AddressSpaceRegion::build()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L95-L116) <!-- co-type function --> ^co-dea5b7bdd0608a49
  - [dbs_address_space::region::AddressSpaceRegion::create_default_memory_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L128-L147) <!-- co-type function --> ^co-892e54123b572810
  - [dbs_address_space::region::AddressSpaceRegion::create_memory_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L160-L254) <!-- co-type function --> ^co-a59dc4e0cd76ad47
  - [dbs_address_space::region::AddressSpaceRegion::create_device_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L261-L275) <!-- co-type function --> ^co-ad142b7c55a04169
  - [dbs_address_space::region::AddressSpaceRegion::create_firmware_region()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L283-L300) <!-- co-type function --> ^co-eb7c72e9262b4d16
  - [dbs_address_space::region::AddressSpaceRegion::region_type()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L303-L305) <!-- co-type function --> ^co-15935458be2bcdc2
  - [dbs_address_space::region::AddressSpaceRegion::len()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L308-L310) <!-- co-type function --> ^co-1d2013b10c5a4e6a
  - [dbs_address_space::region::AddressSpaceRegion::start_addr()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L313-L315) <!-- co-type function --> ^co-ea061394aad5d438
  - [dbs_address_space::region::AddressSpaceRegion::last_addr()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L318-L321) <!-- co-type function --> ^co-d057e6314b76bdf4
  - [dbs_address_space::region::AddressSpaceRegion::perm_flags()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L324-L326) <!-- co-type function --> ^co-9ffad871cb33e0ca
  - [dbs_address_space::region::AddressSpaceRegion::set_perm_flags()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L329-L331) <!-- co-type function --> ^co-65fcee51a1fb9e9c
  - [dbs_address_space::region::AddressSpaceRegion::prot_flags()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L334-L336) <!-- co-type function --> ^co-73da1a86d6f47335
  - [dbs_address_space::region::AddressSpaceRegion::set_prot_flags()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L339-L341) <!-- co-type function --> ^co-fb2d3597b52e33d7
  - [dbs_address_space::region::AddressSpaceRegion::host_numa_node_id()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L344-L346) <!-- co-type function --> ^co-5fcd923e0963bdbf
  - [dbs_address_space::region::AddressSpaceRegion::set_host_numa_node_id()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L349-L351) <!-- co-type function --> ^co-4f2794fb0ab722f6
  - [dbs_address_space::region::AddressSpaceRegion::has_file()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L354-L356) <!-- co-type function --> ^co-eb7682bf9ed42811
  - [dbs_address_space::region::AddressSpaceRegion::file_offset()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L359-L361) <!-- co-type function --> ^co-2e37c3fe4693795e
  - [dbs_address_space::region::AddressSpaceRegion::set_file_offset()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L364-L366) <!-- co-type function --> ^co-09e2c490e5df2053
  - [dbs_address_space::region::AddressSpaceRegion::set_hotplug()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L369-L371) <!-- co-type function --> ^co-db994bc871a03fb0
  - [dbs_address_space::region::AddressSpaceRegion::is_hotplug()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L374-L376) <!-- co-type function --> ^co-955c54fbc93c6d80
  - [dbs_address_space::region::AddressSpaceRegion::set_hugepage()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L379-L381) <!-- co-type function --> ^co-5fbca0156efe028d
  - [dbs_address_space::region::AddressSpaceRegion::is_hugepage()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L384-L386) <!-- co-type function --> ^co-a0facd7cbafca885
  - [dbs_address_space::region::AddressSpaceRegion::set_anonpage()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L389-L391) <!-- co-type function --> ^co-c903b15278edafef
  - [dbs_address_space::region::AddressSpaceRegion::is_anonpage()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L394-L396) <!-- co-type function --> ^co-e4ab22f085f37ee1
  - [dbs_address_space::region::AddressSpaceRegion::is_valid()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L399-L401) <!-- co-type function --> ^co-f0520552f7e27a0c
  - [dbs_address_space::region::AddressSpaceRegion::intersect_with()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L404-L416) <!-- co-type function --> ^co-c2662bfb48670439

<!-- code-outline format=1 -->
## 待归类 · c9756346
- [Dragonball Vm Memory Type is different from phys machine](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/region.rs#L18-L23) <!-- co-type block --> <!-- co-inbox pending --> <!-- co-status draft --> ^co-a0854b3c22f3c0a6
  <!-- co-detail -->
  本段解释如下:

  物理机内存可能有不同的属性: 
  + (non-) volatile
  * ro/rw
  * (non-)executable

   但是虚拟机可以扩展更多的属性，来让host/guest来更好的协作（我认为是半虚拟化??), 例如 
  * OS memory/firmware memory
  <!-- /co-detail -->
