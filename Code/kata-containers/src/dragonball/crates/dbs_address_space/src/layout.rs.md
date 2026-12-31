
# src/dragonball/crates/dbs_address_space/src/layout.rs

<!-- code-outline format=1 -->
## dbs_address_space::layout::AddressSpaceLayout · c9756346
- [dbs_address_space::layout::AddressSpaceLayout](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L32-L82) <!-- co-type class --> <!-- co-archive symbol --> <!-- co-ranges 32-36,37-82 --> ^co-9de9e3fc332c71d7
  - [L35](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L35) 💬 另外Non-memory region 应该在[mem_end,phys_end)区域中
  - [L34](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L34) 💬 我个人感觉，应该将usable_end  也加进去
  - [struct dbs_address_space::layout::AddressSpaceLayout](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L37-L46) 用于描述整个地址空间布局 <!-- co-type struct --> <!-- co-decl struct AddressSpaceLayout 37 46 --> <!-- co-status question --> ^co-066b5d2023d58170
    <!-- co-detail -->
    布局如下:
    ```
                  Guest Physical Address Space
                  (GPA)

     High Address
          ^
          |
          +--------------------------+  phys_end
          |                          |
          |    Non-memory Region     |
          |    (MMIO / PCI BAR)      |
          |                          |
          +--------------------------+  mem_end
          |                          |
          |    Other Memory Space    |
          |                          |
          +--------------------------+  usable_end
          |                          |
          |                          |
          |    Usable Memory         |
          |    (Guest RAM)           |
          |                          |
          |                          |
          +--------------------------+  mem_start
          |
          v
     Low Address
    ```

    四个字段分割三个区域

    > [!question] 这里应该都是左闭右开
    <!-- /co-detail -->
    - [dbs_address_space::layout::AddressSpaceLayout.phys_end](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L39) 物理地址结束 <!-- co-type block --> <!-- co-field AddressSpaceLayout.phys_end 39 39 --> <!-- co-datatype u64 --> ^co-308ef6e4a6f38673
      <!-- co-detail -->
      和 `mem_start` 共同构成了全部的地址空间范围
      `[mem_start, `
      <!-- /co-detail -->
    - [dbs_address_space::layout::AddressSpaceLayout.mem_start](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L41) 物理地址开始 <!-- co-type block --> <!-- co-field AddressSpaceLayout.mem_start 41 41 --> <!-- co-datatype u64 --> ^co-bbc6312786b1d256
    - [dbs_address_space::layout::AddressSpaceLayout.mem_end](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L43) guest memory end(Normal memory end) <!-- co-type block --> <!-- co-field AddressSpaceLayout.mem_end 43 43 --> <!-- co-datatype u64 --> <!-- co-status question --> ^co-66e4fb5d137d0475
      <!-- co-detail -->
      什么叫Normal memory。我个人理解为内存条上的地址。而对应的non-Normal memory 可以出了内存条上的地址，e.g. 设备地址空间

      这里我个人认为 `phys_start == mem_start`, 而 `phys_start -- mem_end` 就是整个内存条的空间。也就是`dragonball`在设计时，刻意将`normal address` 放到 ==低地址==，而将 其他地址空间放到 ==高地址==
      <!-- /co-detail -->
    - [dbs_address_space::layout::AddressSpaceLayout.usable_end](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L45) guest OS 可用的内存地址终点 <!-- co-type block --> <!-- co-field AddressSpaceLayout.usable_end 45 45 --> <!-- co-datatype u64 --> <!-- co-status question --> ^co-73e6e31c2b9bb198
      <!-- co-detail -->
      Guest 可以将内存预留给Firmware 一部分，所以从这里也能看出来，分给Firmware的区域也是位于较高的地址空间。

      <!-- /co-detail -->
  - [dbs_address_space::layout::AddressSpaceLayout::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L50-L57) <!-- co-type function --> ^co-d438a66712bcce48
  - [dbs_address_space::layout::AddressSpaceLayout::is_region_valid()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/crates/dbs_address_space/src/layout.rs#L60-L81) <!-- co-type function --> ^co-f765435bd3b2f0b8

[[Code/kata-containers/src/dragonball/crates/dbs_address_space/src/region.rs#^co-e75d1e9a09c60e63|AddressSpaceRegionType]]