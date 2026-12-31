# src/runtime-rs/crates/runtimes/virt_container/src/lib.rs

<!-- code-outline format=1 -->
## virt_container::VirtContainer · c9756346
- [virt_container::VirtContainer](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L73-L222) <!-- co-type class --> <!-- co-archive symbol --> ^co-b50ebd14778953a3
  - [struct virt_container::VirtContainer](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L73) <!-- co-type struct --> <!-- co-decl struct VirtContainer 73 73 --> ^co-a22b1ba2b6aac638
  - [<virt_container::VirtContainer as RuntimeHandler>::init()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L77-L119) <!-- co-type function --> ^co-9240f250c42f10c1
  - [<virt_container::VirtContainer as RuntimeHandler>::name()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L121-L123) <!-- co-type function --> ^co-51668cf9d5b99241
  - [<virt_container::VirtContainer as RuntimeHandler>::new_handler()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L125-L127) <!-- co-type function --> ^co-0e26f86e9a037a5d
  - [<virt_container::VirtContainer as RuntimeHandler>::new_instance()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L130-L216) <!-- co-type function --> ^co-3a94b245e20697a4
    - [if factory.enable_template { match_template_path(&config) {...} }](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L138-L148) 从 `TomlConfig`中获取 `Factory`, 判断是否允许从快照启动，如果允许，还需要看下有是否满足要求的快照 <!-- co-type block --> ^co-f82cd16e6c341637
      <!-- co-detail -->
      <!-- co-access https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fruntime%2Drs%2Fcrates%2Fruntimes%2Fvirt_container%2Fsrc%2Flib.rs Factory.enable_template --> L139 读取 `factory` [[Code/kata-containers/src/libs/kata-types/src/config/hypervisor/mod.rs#^co-d3394a90adfbb76b|Factory.enable_template]]
      <!-- co-access https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fruntime%2Drs%2Fcrates%2Fruntimes%2Fvirt_container%2Fsrc%2Flib.rs Factory.enable_template --> L144 写入 `factory` [[Code/kata-containers/src/libs/kata-types/src/config/hypervisor/mod.rs#^co-d3394a90adfbb76b|Factory.enable_template]]
      <!-- /co-detail -->
      - [matching_template_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L140) <!-- co-type call --> ^co-5ad6c359d3e17a3c
      - [match matching_template_path(&config)](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L140-L147) 尝试根据当前`config(TomlConfig)`获取 template path <!-- co-type flow --> ^co-ea6b0af7dae127b7
        - [Err(e) => factory.enable_template](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L142-L146) 如果没有找到合适的template，则回退成冷启动 <!-- co-type flow --> ^co-cd00156ddd4b230a
  - [<virt_container::VirtContainer as RuntimeHandler>::cleanup()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/lib.rs#L218-L221) <!-- co-type function --> ^co-8d8ccbc397e40e96

kata_types::config::runtime::[[Code/kata-containers/src/libs/kata-types/src/config/runtime.rs#^co-1f99a4c4aa08bf4d|Runtime]]
crate::mmap::[[Code/rust-vmm/vm-memory/src/mmap/mod.rs#^co-1bd67bf3fff757f9|GuestRegionMmap]]
