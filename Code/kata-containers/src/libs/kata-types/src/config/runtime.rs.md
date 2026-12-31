# src/libs/kata-types/src/config/runtime.rs

<!-- code-outline format=1 -->
## kata_types::config::runtime::Runtime · c9756346
- [kata_types::config::runtime::Runtime](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L30-L351) <!-- co-type class --> <!-- co-archive symbol --> ^co-1f99a4c4aa08bf4d
  - [struct kata_types::config::runtime::Runtime](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L32-L238) <!-- co-type struct --> <!-- co-decl struct Runtime 32 238 --> ^co-71a8d7a53a0dc880
    - [kata_types::config::runtime::Runtime.name](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L35) <!-- co-type block --> <!-- co-field Runtime.name 35 35 --> <!-- co-datatype String --> ^co-48e8651819b1a3d3
    - [kata_types::config::runtime::Runtime.hypervisor_name](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L39) 通过配置文件指定hypervisor_name <!-- co-type block --> <!-- co-field Runtime.hypervisor_name 39 39 --> <!-- co-datatype String --> ^co-6bb0638ea27701f4
      <!-- co-detail -->
      通过`configration.toml`指定 `hypervisor_name`

      例如:
      ```
      [runtime]
      hypervisor_name = "dragonball"
      # 生效的table
      [hypervisor.dragonball]
      xxxx

      # 不生效
      [hypervisor.qemu]
      ```
      如果按照上面的配置， 该成员被赋值为 "dragonball", 另外, `TomlConfig.hypervisor` 的hashtable中可能有上面两个，但是，处理流程会根据 该字段来获取指定的 Hypervisor:


      e.g.

      `kata_types::config::TomlConfig::get_factory()`
      <!-- /co-detail -->
    - [kata_types::config::runtime::Runtime.agent_name](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L43) <!-- co-type block --> <!-- co-field Runtime.agent_name 43 43 --> <!-- co-datatype String --> ^co-871a78f08a134eae
    - [kata_types::config::runtime::Runtime.debug](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L47) <!-- co-type block --> <!-- co-field Runtime.debug 47 47 --> <!-- co-datatype bool --> ^co-19dd9e62d2605d83
    - [kata_types::config::runtime::Runtime.log_level](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L58) <!-- co-type block --> <!-- co-field Runtime.log_level 58 58 --> <!-- co-datatype String --> ^co-1d998f783862d3fb
    - [kata_types::config::runtime::Runtime.experimental](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L65) <!-- co-type block --> <!-- co-field Runtime.experimental 65 65 --> <!-- co-datatype Vec%3CString%3E --> ^co-abdcad6969509304
    - [kata_types::config::runtime::Runtime.internetworking_model](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L77) <!-- co-type block --> <!-- co-field Runtime.internetworking_model 77 77 --> <!-- co-datatype String --> ^co-84db5d48f736a01b
    - [kata_types::config::runtime::Runtime.disable_new_netns](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L90) <!-- co-type block --> <!-- co-field Runtime.disable_new_netns 90 90 --> <!-- co-datatype bool --> ^co-f9aedda5ddeb5ae2
    - [kata_types::config::runtime::Runtime.sandbox_bind_mounts](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L101) <!-- co-type block --> <!-- co-field Runtime.sandbox_bind_mounts 101 101 --> <!-- co-datatype Vec%3CString%3E --> ^co-55ffbc71a72014cf
    - [kata_types::config::runtime::Runtime.sandbox_cgroup_only](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L111) <!-- co-type block --> <!-- co-field Runtime.sandbox_cgroup_only 111 111 --> <!-- co-datatype bool --> ^co-057ef1d65095bfc4
    - [kata_types::config::runtime::Runtime.enable_vcpus_pinning](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L120) <!-- co-type block --> <!-- co-field Runtime.enable_vcpus_pinning 120 120 --> <!-- co-datatype bool --> ^co-ed8ae8a9ad55c479
    - [kata_types::config::runtime::Runtime.enable_tracing](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L125) <!-- co-type block --> <!-- co-field Runtime.enable_tracing 125 125 --> <!-- co-datatype bool --> ^co-de83996902419d05
    - [kata_types::config::runtime::Runtime.otlp_endpoint](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L128) <!-- co-type block --> <!-- co-field Runtime.otlp_endpoint 128 128 --> <!-- co-datatype String --> ^co-6d97ec7ef47c0377
    - [kata_types::config::runtime::Runtime.otlp_user](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L131) <!-- co-type block --> <!-- co-field Runtime.otlp_user 131 131 --> <!-- co-datatype String --> ^co-1de150b710044178
    - [kata_types::config::runtime::Runtime.otlp_password](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L134) <!-- co-type block --> <!-- co-field Runtime.otlp_password 134 134 --> <!-- co-datatype String --> ^co-e55f646366f6f420
    - [kata_types::config::runtime::Runtime.jaeger_endpoint](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L139) <!-- co-type block --> <!-- co-field Runtime.jaeger_endpoint 139 139 --> <!-- co-datatype String --> ^co-84b18b89f5571c76
    - [kata_types::config::runtime::Runtime.jaeger_user](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L142) <!-- co-type block --> <!-- co-field Runtime.jaeger_user 142 142 --> <!-- co-datatype String --> ^co-af85b472318f8fce
    - [kata_types::config::runtime::Runtime.jaeger_password](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L145) <!-- co-type block --> <!-- co-field Runtime.jaeger_password 145 145 --> <!-- co-datatype String --> ^co-a2335b995a01d210
    - [kata_types::config::runtime::Runtime.enable_pprof](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L149) <!-- co-type block --> <!-- co-field Runtime.enable_pprof 149 149 --> <!-- co-datatype bool --> ^co-8853e46fd7357429
    - [kata_types::config::runtime::Runtime.static_sandbox_resource_mgmt](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L154) <!-- co-type block --> <!-- co-field Runtime.static_sandbox_resource_mgmt 154 154 --> <!-- co-datatype bool --> ^co-4aaf433ba788f59c
    - [kata_types::config::runtime::Runtime.disable_guest_seccomp](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L159) <!-- co-type block --> <!-- co-field Runtime.disable_guest_seccomp 159 159 --> <!-- co-datatype bool --> ^co-c344f111f30213fc
    - [kata_types::config::runtime::Runtime.emptydir_mode](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L169) <!-- co-type block --> <!-- co-field Runtime.emptydir_mode 169 169 --> <!-- co-datatype String --> ^co-576973207e22c925
    - [kata_types::config::runtime::Runtime.vfio_mode](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L184) <!-- co-type block --> <!-- co-field Runtime.vfio_mode 184 184 --> <!-- co-datatype String --> ^co-a83ddffd838607c1
    - [kata_types::config::runtime::Runtime.vendor](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L188) <!-- co-type block --> <!-- co-field Runtime.vendor 188 188 --> <!-- co-datatype RuntimeVendor --> ^co-b444e6811b6375ba
    - [kata_types::config::runtime::Runtime.keep_abnormal](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L194) <!-- co-type block --> <!-- co-field Runtime.keep_abnormal 194 194 --> <!-- co-datatype bool --> ^co-c70f518880e137aa
    - [kata_types::config::runtime::Runtime.dan_conf](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L205) <!-- co-type block --> <!-- co-field Runtime.dan_conf 205 205 --> <!-- co-datatype String --> ^co-f9f72eb7d79eab33
    - [kata_types::config::runtime::Runtime.shared_mounts](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L209) <!-- co-type block --> <!-- co-field Runtime.shared_mounts 209 209 --> <!-- co-datatype Vec%3CSharedMount%3E --> ^co-3f8ea0b4ced8bb44
    - [kata_types::config::runtime::Runtime.use_passfd_io](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L213) <!-- co-type block --> <!-- co-field Runtime.use_passfd_io 213 213 --> <!-- co-datatype bool --> ^co-dc9e00ff62f08976
    - [kata_types::config::runtime::Runtime.passfd_listener_port](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L217) <!-- co-type block --> <!-- co-field Runtime.passfd_listener_port 217 217 --> <!-- co-datatype u32 --> ^co-0b5da9ad747906e6
    - [kata_types::config::runtime::Runtime.pod_resource_api_sock](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L237) <!-- co-type block --> <!-- co-field Runtime.pod_resource_api_sock 237 237 --> <!-- co-datatype String --> ^co-f8fec284ce9d1bcc
  - [<kata_types::config::runtime::Runtime as ConfigOps>::adjust_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L245-L295) <!-- co-type function --> ^co-ba62f9191c5579c5
  - [<kata_types::config::runtime::Runtime as ConfigOps>::validate()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L297-L343) <!-- co-type function --> ^co-42d0d2c8e0c68040
  - [kata_types::config::runtime::Runtime::is_experiment_enabled()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-types/src/config/runtime.rs#L348-L350) <!-- co-type function --> ^co-b7aff72876716158
