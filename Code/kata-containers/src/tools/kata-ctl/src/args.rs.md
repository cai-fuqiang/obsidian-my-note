# src/tools/kata-ctl/src/args.rs

<!-- code-outline format=1 -->
## FactoryArgs · c9756346
- [kata_ctl::args::FactoryArgs](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/args.rs#L111-L127) <!-- co-type class --> ^co-863e7550aae42e10
  - [struct kata_ctl::args::FactoryArgs](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/args.rs#L112-L127) `kata-ctl factory `的命令行参数 <!-- co-type struct --> <!-- co-decl struct FactoryArgs 112 127 --> <!-- co-status todo --> ^co-1d381254c931
    - [kata_ctl::args::FactoryArgs.config](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/args.rs#L115) <!-- co-type block --> <!-- co-field FactoryArgs.config 115 115 --> ^co-81d1117cae3a
    - [kata_ctl::args::FactoryArgs.cpus_override](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/args.rs#L119) 指定模版的cpu 规格，请见详细注释 <!-- co-type block --> <!-- co-field FactoryArgs.cpus_override 119 119 --> <!-- co-status review --> <!-- co-fieldset %E6%8C%87%E5%AE%9A%E6%A8%A1%E7%89%88%E7%9A%84cpu%E5%86%85%E5%AD%98%E8%A7%84%E6%A0%BC --> ^co-478ac76213c7717a
      <!-- co-detail -->
      通过`kata-ctl factory <subcommand> --cpus` 指定，表示该template 所使用的cpu 规格。

      举个例子，当配置了:
      ```
      [runtime]
      static_sandbox_resource_mgmt = true
      [hypervisor.dragonball]
      overhead_memory = 32
      overhead_vcpus = 0.2
      ```
      这时， 使用的是`static`的方式，假设pod request如下:
      ```json
      {
        "linux": {
          "resources": {
            "cpu_period": 100000,
            "cpu_quota": 1600000,
            "memory_limit_in_bytes": 10737418240
          }
      }
      ```
      VM vcpu内存如下:
      * vcpu : `overhead_vcpus + pod request`
      $$
      \left\lceil 0.2+\frac{160000}{10000}\right\rceil
      = \lceil 16.2\rceil
      = 17
      $$
      * mem_sib: `override_memory + pod request`
      $$
      10737418240 + 32 * 1024 * 1024 = 1056M
      $$
      <!-- /co-detail -->
    - [kata_ctl::args::FactoryArgs.memory_override_mib](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/args.rs#L123) 作用类似于 cpus_overrides <!-- co-style default layers --> <!-- co-type block --> <!-- co-field FactoryArgs.memory_override_mib 123 123 --> <!-- co-fieldset %E6%8C%87%E5%AE%9A%E6%A8%A1%E7%89%88%E7%9A%84cpu%E5%86%85%E5%AD%98%E8%A7%84%E6%A0%BC --> <!-- co-status done --> ^co-1089609fd976c434
    - [kata_ctl::args::FactoryArgs.command](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/args.rs#L126) <!-- co-type block --> <!-- co-field FactoryArgs.command 126 126 --> <!-- co-status todo --> ^co-807546c5234dba88
      <!-- co-detail -->
      <!-- co-relation https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Ftools%2Fkata%2Dctl%2Fsrc%2Fargs.rs%23L126 https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Ftools%2Fkata%2Dctl%2Fsrc%2Fargs.rs%23L129%2DL139 --> L126 内嵌 [[#^co-0acbdcb040fa1945|FactorySubCommand]] · FactorySubCommand 的类型定义
      <!-- /co-detail -->

<!-- code-outline format=1 -->
## struct FactorySubCommand · c9756346
- [enum kata_ctl::args::FactorySubCommand](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/args.rs#L129-L139) <!-- co-type struct --> <!-- co-decl struct FactorySubCommand 129 139 --> ^co-0acbdcb040fa1945
