# src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs

<!-- code-outline format=1 -->
## FactoryConfig · c9756346
- [virt_container::factory::FactoryConfig](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L35-L68) <!-- co-type class --> ^co-5fd8dfa93c67dd3d
  - [struct virt_container::factory::FactoryConfig](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L35-L47) <!-- co-type struct --> <!-- co-decl struct FactoryConfig 35 47 --> ^co-360267137e0e2d82
    - [virt_container::factory::FactoryConfig.template_path](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L38) <!-- co-type block --> <!-- co-field FactoryConfig.template_path 38 38 --> <!-- co-datatype PathBuf --> ^co-112879c9df89ebe2
    - [virt_container::factory::FactoryConfig.vm_config](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L42) <!-- co-type block --> <!-- co-field FactoryConfig.vm_config 42 42 --> <!-- co-datatype VmConfig --> ^co-13f788e0862c4b08
    - [virt_container::factory::FactoryConfig.template](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L46) <!-- co-type block --> <!-- co-field FactoryConfig.template 46 46 --> <!-- co-datatype bool --> ^co-f3e353a765e5aae0
  - [virt_container::factory::FactoryConfig::matching_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L60-L67) <!-- co-type function --> ^co-3cf7329c7748cafc
    - [Template::fetch()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L62) 根据`vm_config`, `template_path` 获取Template。注意，`Template::fetch()` 会判断`template_path`是否存在 <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-b1e64406d00e0509|函数定义]] ^co-b5ae8ff40fa9c532
    - [Template::load_vm_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L63) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-789b17ff7dd9782b|函数定义]] ^co-48c0c020e3e6c72b
    - [if Template::load_vm_config(&template.state_path)? != expected](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L63-L65) 这里重新加载了当前环境中的template path 中的`config.json`文件，比对两个`config`是否相同 <!-- co-type flow --> <!-- co-status done --> ^co-77da69fcd098a8c2
      <!-- co-detail -->
      > [!faq] 前面不是比对了 `template_path` 么,  为什么还要再全量数据比对下。
      > 因为`template_path` 是通过`sha256` 摘要，其并不能说明两个config完全相同，所以还需要再比对下全量数据
      >
      > 就和`hashtable`一样，我们需要获取key hash后，再遍历链表成员时，在全量比对`key`
      <!-- /co-detail -->
  - [virt_container::factory::FactoryConfig::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L50-L58) <!-- co-type function --> ^co-74b53f1490c9
    - [virt_container::factory::vm::VmConfig::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L51) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-bccea3d1b415|函数定义]] ^co-17068ffaecad
    - [virt_container::factory::template_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L55) <!-- co-type call --> [[#^co-6a866f410938|函数定义]] ^co-1dee8742435b

<!-- code-outline format=1 -->
## template_path() · c9756346
- [virt_container::factory::template_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L70-L84) 根据`VmConfig` 的特征生成特定的 "path" 作为 `template`存储路径; <!-- co-type function --> <!-- co-status draft --> ^co-6a866f410938
  - [let Some(pool) = &factory.template_pool else](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L72-L74) `factory.template_pool` 不是 None的话，则继续向下执行`75`行, 如果是None，则直接返回 `factory.template_path` <!-- co-type flow --> <!-- co-status review --> ^co-cbdec7ab968a
    <!-- co-detail -->
    这个类似于下面模式匹配代码:
    ```rust
    let pool = match &factory.template_pool {
        Some(pool) => pool,
        None => {
            return Ok(PathBuf::from(&factory.template_path));
        }
    };
    ```
    <!-- /co-detail -->
  - [if !pool.is_absolute() return ERR()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L76-L78) 必须是 ==绝对路径== <!-- co-type flow --> ^co-f5a0e11ebd0d
  - [virt_container::factory::vm_config_value()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L80) <!-- co-type call --> [[#^co-3d99073035ce|函数定义]] ^co-a78baa54a5ed
  - [排序所有objects](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L81) <!-- co-type block --> ^co-95f8d61f5cc2
  - [计算模板池子目录](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L82-L83) 序列化排序后的配置，生成 vm- 加十六进制摘要的目录名。 <!-- co-type block --> ^co-pool-key

<!-- code-outline format=1 -->
## vm_config_value() · c9756346
- [virt_container::factory::vm_config_value()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L92-L106) <!-- co-type function --> ^co-3d99073035ce
  - [if config.hypervisor_config.factory.template_pool.is_some()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L95-L103) 如果配置了`template_pool`, 则将资源计算方式统一化：都统一为通过 `default_vcpus`, `default_memory`计算` <!-- co-type flow --> <!-- co-status question --> ^co-f43f2940f15b
    <!-- co-detail -->
    所以`default_vcpus`就是pod 所需要的全部的资源量，所以将`overhead_xxxx`置为0，避免重复计算。

    > [!question] 需要再看下最终启动`vcpu`，`memory`时，如何确定最终资源的。
    <!-- /co-detail -->
    - [cpu.default_vcpus = cpu.default_vcpus.ceil();](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L98) 将`default_vcpus`向上取整 <!-- co-type block --> <!-- co-status question --> ^co-97284bc4a836
      <!-- co-detail -->
      > [!question] 在前面的流程中没有向上取整么?
      <!-- /co-detail -->
    - [config.hypervisor_config.factory = Default::default();](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L101-L102) **快照** 存放 **位置**，**不会影响==guest的配置==**，所以这里将其重置。 <!-- co-type flow --> ^co-b0ddff973dd4
  - [Ok(serde_json::to_value(config)?)](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L105) 将整个的`VmConfig`转换为json <!-- co-type block --> ^co-8c2b1704f05f
    <!-- co-detail -->
    debug了下，这是`config`打印出来，让`deepseek`转换的json 标准格式文本

    ```json
    {
      "agent_config": {
        "cdh_api_timeout_ms": 50000,
        "container_pipe_size": 1,
        "create_container_timeout": 30000,
        "debug_console_enabled": true,
        "dial_timeout_ms": 10,
        "enable_debug": false,
        "enable_tracing": false,
        "health_check_request_timeout_ms": 90000,
        "kernel_modules": [],
        "launch_process_timeout": 0,
        "log_level": "info",
        "log_port": 1025,
        "mem_agent": {
          "compact_disable": false,
          "compact_force_times": 9223372036854775807,
          "compact_order": 9,
          "compact_period_psi_percent_limit": 1,
          "compact_period_secs": 600,
          "compact_psi_percent_limit": 5,
          "compact_sec_max": 180,
          "compact_threshold": 1024,
          "enable": false,
          "memcg_disable": false,
          "memcg_eviction_batch_pages": null,
          "memcg_eviction_psi_percent_limit": 1,
          "memcg_eviction_run_aging_count_min": 3,
          "memcg_period_psi_percent_limit": 1,
          "memcg_period_secs": 600,
          "memcg_swap": false,
          "memcg_swappiness_max": 50
        },
        "passfd_listener_port": 1027,
        "policy": "",
        "reconnect_timeout_ms": 3000,
        "server_port": 1024,
        "visible_cdi_devices": false
      },
      "agent_name": "kata",
      "hypervisor_config": {
        "block_device_aio": "io_uring",
        "block_device_cache_direct": false,
        "block_device_cache_noflush": false,
        "block_device_cache_set": false,
        "block_device_driver": "virtio-blk-mmio",
        "block_device_logical_sector_size": 0,
        "block_device_physical_sector_size": 0,
        "block_device_read_only_slots": 1,
        "boot_from_template": false,
        "boot_to_be_template": false,
        "cold_plug_vfio": "",
        "confidential_guest": false,
        "cpu_features": "",
        "cpu_model": "",
        "ctlpath": "",
        "default_bridges": 0,
        "default_gpu_model": "",
        "default_gpus": 0,
        "default_maxmemory": 128295,
        "default_maxvcpus": 2,
        "default_memory": 2048,
        "default_vcpus": 2.0,
        "device_state_path": "",
        "disable_guest_selinux": true,
        "disable_image_nvdimm": false,
        "disable_nested_virtualization": null,
        "disable_nesting_checks": false,
        "disable_seccomp": false,
        "disable_selinux": false,
        "disable_vhost_net": false,
        "disk_rate_limiter_bw_max_rate": 0,
        "disk_rate_limiter_bw_one_time_burst": null,
        "disk_rate_limiter_ops_max_rate": 0,
        "disk_rate_limiter_ops_one_time_burst": null,
        "enable_annotations": [
          "enable_iommu",
          "kernel_params",
          "kernel_verity_params",
          "default_vcpus",
          "default_memory"
        ],
        "enable_debug": false,
        "enable_guest_swap": false,
        "enable_hugepages": false,
        "enable_iommu": false,
        "enable_iommu_platform": false,
        "enable_iothreads": false,
        "enable_mem_prealloc": false,
        "enable_network_offloads": false,
        "enable_vhost_user_store": false,
        "enable_virtio_mem": false,
        "entropy_source": "/dev/urandom",
        "ext4_upper_dir": "/export/kata-upper-reflink/instances",
        "ext4_upper_template": "/export/kata-upper-reflink/templates/base.ext4.30G",
        "extra_monitor_socket": "",
        "factory": {
          "enable_template": false,
          "template_path": ""
        },
        "firmware": "",
        "guest_extension_images": [],
        "guest_hook_path": "",
        "guest_memory_dump_paging": false,
        "guest_memory_dump_path": "",
        "guest_swap_create_threshold_secs": 60,
        "guest_swap_path": "/run/kata-containers/swap",
        "guest_swap_size_percent": 100,
        "hugepage_type": "hugetlbfs",
        "hypervisor_socket": "",
        "hypervisor_timeout": 0,
        "image": "/opt/kata/share/kata-containers/kata-ubuntu-resolute.image-2026-12-28",
        "indep_iothreads": 0,
        "initdata": "",
        "initrd": "",
        "jailer_path": "",
        "kernel": "/opt/kata/share/kata-containers/vmlinux-fix-term-estale-2026-12-21",
        "kernel_params": "agent.cdh_api_timeout=50 agent.container_pipe_size=1 agent.debug_console agent.debug_console_vport=1026 console=ttyS1 agent.log_vport=1025",
        "kernel_verity_params": "",
        "log_level": "info",
        "machine_accelerators": "",
        "machine_type": "",
        "memory_offset": 0,
        "memory_path": "",
        "memory_slots": 128,
        "network_queues": 1,
        "num_queues": 1,
        "overhead_memory": 0,
        "overhead_vcpus": 0.0,
        "path": "",
        "pcie_root_port": 0,
        "pcie_switch_port": 0,
        "pflashes": [],
        "prefetch_list_path": "",
        "queue_size": 128,
        "reclaim_guest_freed_memory": false,
        "rootfs_type": "erofs",
        "rootless": false,
        "rootless_user": null,
        "rx_rate_limiter_max_rate": 0,
        "seccomp_sandbox": null,
        "selinux_label": null,
        "sev_snp_guest": false,
        "shared_fs": "inline-virtio-fs",
        "snp_guest_policy": 196608,
        "snp_id_auth": "",
        "snp_id_block": "",
        "tdx_quote_generation_service_socket_port": 4050,
        "tx_rate_limiter_max_rate": 0,
        "valid_ctlpaths": [],
        "valid_entropy_sources": [
          "/dev/urandom",
          "/dev/random",
          ""
        ],
        "valid_hypervisor_paths": [],
        "valid_jailer_paths": [],
        "valid_vhost_user_store_paths": [],
        "valid_virtio_fs_daemon_paths": [],
        "vhost_user_store_path": "",
        "virtio_fs_cache": "auto",
        "virtio_fs_cache_size": 0,
        "virtio_fs_daemon": "",
        "virtio_fs_extra_args": [
          "-o",
          "announce_submounts"
        ],
        "virtio_fs_is_dax": false,
        "virtio_fs_queue_size": 0,
        "vm_rootfs_driver": "virtio-blk-mmio"
      },
      "hypervisor_name": "dragonball"
    }
    ```
    <!-- /co-detail -->

<!-- code-outline format=1 -->
## validate_factory_config() · c9756346
- [virt_container::factory::validate_factory_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L108-L121) 通过`TomlConfig` 获取 `factory_config`, 并返回`(toml_config, factory_config)` 二元组。 <!-- co-type function --> <!-- co-status done --> ^co-d11e0db9af84
  - [virt_container::factory::FactoryConfig::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L114) <!-- co-type call --> [[#^co-74b53f1490c9|函数定义]] ^co-99ec144cbce8

<!-- code-outline format=1 -->
## init_factory_command() · c9756346
- [virt_container::factory::init_factory_command()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L123-L133) <!-- co-type function --> <!-- co-group co-620b7bed32f761ec --> ^co-7dee9d6237b1e81d
  - [init_factory_command()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L123) <!-- co-type block --> ^co-1ed11d3a842621f8
  - [virt_container::factory::validate_factory_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L124) <!-- co-type call --> [[#^co-d11e0db9af84|函数定义]] ^co-f8a7b7c80e0f
  - [virt_container::factory::new_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L126) <!-- co-type call --> [[#^co-05900d45fa24f6d8|函数定义]] ^co-a5c7f0bece4d804d

<!-- code-outline format=1 -->
## new_factory() · c9756346
- [virt_container::factory::new_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L158-L177) <!-- co-type function --> ^co-05900d45fa24f6d8
  - [virt_container::factory::template::Template::create()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L170) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-07acadbc1fc7b039|函数定义]] ^co-c0766bbca948c3c4

<!-- code-outline format=1 -->
## virt_container::factory::matching_template_path() · c9756346
- [virt_container::factory::matching_template_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L87-L89) 根据`config` 实例化`FactoryConfig`, 在调用`FactoryConfig.matching_path()` <!-- co-type function --> <!-- co-group co-83fc1020b94695b6 --> ^co-d42d686290c4b8a3
  <!-- co-detail -->
  > [!note] `FactoryConfig` 实例化过程中，会根据`config`, 生成 `template_path`
  <!-- /co-detail -->
  - [virt_container::factory::FactoryConfig::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L88) <!-- co-type call --> [[#^co-74b53f1490c9|函数定义]] ^co-7ba2965e39945437

<!-- code-outline format=1 -->
## virt_container::factory::destroy_factory_command() · c9756346
- [virt_container::factory::destroy_factory_command()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L135-L146) 销毁factory入口 <!-- co-type function --> <!-- co-group co-9129ad3be8a92996 --> ^co-93cc7334277c9525
  - [close_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L142) <!-- co-type call --> [[#^co-324f61b1675a5371|函数定义]] ^co-27f6d4ec17100f40

<!-- code-outline format=1 -->
## virt_container::factory::close_factory() · c9756346
- [virt_container::factory::close_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L179-L210) <!-- co-type function --> <!-- co-group co-e462b45e29a9261f --> ^co-324f61b1675a5371
  - [L193](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L193) 💬 执行 umount (非lazy)
  - [L197](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L197) 💬 执行lazyumount
  - [if let Err(e) = umount_all(state_path, false)](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L193-L203) 先尝试直接umount， 如果失败，回退到lazy umount <!-- co-type block --> ^co-d7e2e34881afb62b
    - [umount_all()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L197) <!-- co-type call --> [[Code/kata-containers/src/libs/kata-sys-util/src/mount.rs#^co-7112bab9b4a9d872|函数定义]] ^co-297a7836ec42f9c0
