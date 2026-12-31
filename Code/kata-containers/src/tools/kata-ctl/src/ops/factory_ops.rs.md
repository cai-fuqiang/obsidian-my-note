# src/tools/kata-ctl/src/ops/factory_ops.rs

<!-- code-outline format=1 -->
## handle_factory() · c9756346
- [kata_ctl::ops::factory_ops::handle_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L19-L50) <!-- co-type function --> <!-- co-group co-62b0fc845a6c3122 --> ^co-3001b3870daa8886
  - [load_toml_config](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L22-L25) load toml config: 1. 优先使用`--config` 配置文件指定的配置 2. 否则使用`configration.toml` 中的配置 <!-- co-style default layers --> <!-- co-type block --> <!-- co-status review --> ^co-7161666e0902
    <!-- co-detail -->
    可以通过 `--config` 指定toml 文件

    ```sh
    kata-ctl factory init --config /etc/kata-containers/small.toml
    ```

    而该配置文件中的内容，用来替代`configration.toml`中的`[hypervisor.dragonball.factory]` table

    而完整的表包括下面字段:
    ```
    [hypervisor.dragonball.factory]
    # VM templating support. Once enabled, new VMs are restored from the template
    # initialized with `kata-ctl factory init`.
    #
    # Default false
    enable_template = false

    # Specifies the path of the template memory and device-state files.
    #
    # Default "/run/vc/vm/template"
    template_path = "/run/vc/vm/template"

    # Optional directory for multiple templates, keyed by the effective VM configuration.
    # template_pool = "/run/vc/vm/template-pool"
    ```
    <!-- /co-detail -->
  - [kata_ctl::args::FactoryArgs::apply_size()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L27) 根据配置重新计算 cpu 和memory 资源 <!-- co-type call --> [[#^co-23bc2c6c1be6|函数定义]] ^co-a75097d21d14
  - [virt_container::factory::init_factory_command()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L33) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-7dee9d6237b1e81d|函数定义]] ^co-76062f056e46
  - [factory::destroy_factory_command()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L38) <!-- co-type call --> ^co-e93ac94b03e4e663

<!-- code-outline format=1 -->
## FactoryArgs · c9756346
- [kata_ctl::args::FactoryArgs](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L52-L108) <!-- co-type class --> ^co-6e5b90c5152f0628
  - [kata_ctl::args::FactoryArgs::apply_size()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L53-L107) <!-- co-type function --> ^co-23bc2c6c1be6
    - [获取hypervisor table 相关配置](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L54-L57) <!-- co-type block --> ^co-6a7f4590f960
    - [如果配置了 template_pool](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L59-L65) 如果配置了template_pool ，则必须设置 cpus_override 和memory_override <!-- co-style default git-branch --> <!-- co-type flow --> ^co-9f460103940b
    - [if let Some(cpus) = self.cpus_override](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L69-L78) 如果配置了 `--cpus`, 则用这个配置覆盖`hv.cpu_info.default_vcpus` <!-- co-type block --> ^co-d3e803975c39
      - [ensure(cpus.is_finite() && cpus > 0.0)](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L70-L72) `cpus` 必须是有限数并且`cpus` 必须大于0 <!-- co-type flow --> <!-- co-status question --> ^co-298af41f367f
        <!-- co-detail -->
        我是不是可以理解为$cpus > 0$ && $cpus != +∞$

        > [!question] 什么是有限数，为什么这里要判断有限数
        <!-- /co-detail -->
      - [hv.cpu_info.default_vcpus = cpus;](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L74) 覆盖 default_vcpus <!-- co-type block --> ^co-978c08a8f23b
      - [if static_sizing](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L75-L77) 如果是`static_sizing`, 则覆盖 `default_maxvcpus` <!-- co-type flow --> ^co-762354cc8891
    - [if let Some(memory_mib) = self.memory_override_mib](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L81-L96) 如果配置了 `--memory-mib` <!-- co-type block --> ^co-32ea52f281b5
      - [if memory_mib > memory.default_maxmemory](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L82-L94) 如果配置的值超过 memory.default_maxmemory <!-- co-type flow --> ^co-6c9c397a043a
        - [static_sizing](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L83-L87) 必须`static_sandbox_resource_mgmt = true` <!-- co-type flow --> <!-- co-status review --> ^co-43ab53caed62
          <!-- co-detail -->
          我个人认为当配置了 `static_sandbox_resource_mgmt`为true的语义 会让当前
          `default_maxmemory = VM memory`

          <!-- /co-detail -->
        - [let host_mib = host_memory_mib()?;](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L88-L92) 获取 host_memory (`host_mib`)，保证配置的 `memory_mib` 不超过host memory <!-- co-type flow --> ^co-cd23907b3306
        - [memory.default_maxmemory = memory_mib;](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L93) 让`memory_mib` 覆盖 `memory.default_maxmemory` <!-- co-type block --> ^co-70c541f31bef
      - [memory.default_memory = memory_mib;](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L95) 覆盖 default_memory <!-- co-type block --> ^co-284754ed3501
    - [if static_sizing](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/ops/factory_ops.rs#L98-L104) 如果配置了`static_sizing`, 则要保证`memory.default_memory <= memory.default_maxmemory` <!-- co-type flow --> <!-- co-status question --> ^co-cbd1f1c111ff
      <!-- co-detail -->
      > [!question] 为什么要这个保证
      <!-- /co-detail -->
