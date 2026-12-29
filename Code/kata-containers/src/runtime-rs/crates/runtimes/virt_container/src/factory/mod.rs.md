# src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs

<!-- code-outline format=1 -->
## init_factory_command() · c9756346
- [init_factory_command()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L123) <!-- co-type block --> ^co-1ed11d3a842621f8
- [virt_container::factory::new_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L126) <!-- co-type call --> [[#^co-0d7d13d17a02|函数定义]] ^co-6bed47b2050f

<!-- code-outline format=1 -->
## FactoryConfig · c9756346
- [virt_container::factory::FactoryConfig](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L35-L68) <!-- co-type class --> ^co-5fd8dfa93c67dd3d
  - [virt_container::factory::FactoryConfig::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L50-L58) <!-- co-type function --> ^co-74b53f1490c9
    - [virt_container::factory::vm::VmConfig::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L51) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-bccea3d1b415|函数定义]] ^co-17068ffaecad
    - [virt_container::factory::template_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L55) <!-- co-type call --> [[#^co-6a866f410938|函数定义]] ^co-1dee8742435b

<!-- code-outline format=1 -->
## template_path() · c9756346
- [virt_container::factory::template_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L70-L84) <!-- co-type function --> ^co-6a866f410938
  - [let Some(pool) = &factory.template_pool else](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L72-L74) `factory.template_tool` 不是 None的话，则继续向下执行`75`行, 如果是None，则直接返回 `factory.template_path` <!-- co-type flow --> <!-- co-status review --> ^co-cbdec7ab968a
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
## init_factory_command() · 完整分析 · c9756346
- [virt_container::factory::init_factory_command()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L123-L133) <!-- co-type function --> <!-- co-group co-620b7bed32f761ec --> ^co-7dee9d6237b1e81d
  - [virt_container::factory::validate_factory_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L124) <!-- co-type call --> [[#^co-d11e0db9af84|函数定义]] ^co-f8a7b7c80e0f
  - [virt_container::factory::new_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L126) <!-- co-type call --> [[#^co-05900d45fa24f6d8|函数定义]] ^co-a5c7f0bece4d804d

<!-- code-outline format=1 -->
## new_factory() · c9756346
- [virt_container::factory::new_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L158-L177) <!-- co-type function --> ^co-05900d45fa24f6d8
  - [virt_container::factory::template::Template::create()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L170) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-07acadbc1fc7b039|函数定义]] ^co-c0766bbca948c3c4

<!-- code-outline format=1 -->
## new_factory() · 调用摘录 · c9756346
- [virt_container::factory::new_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L158-L177) <!-- co-type function --> ^co-0d7d13d17a02
  - [virt_container::factory::template::Template::create()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#L170) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-07acadbc1fc7b039|函数定义]] ^co-0b5954133a48
