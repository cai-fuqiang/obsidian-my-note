# src/tools/kata-ctl/src/main.rs

<!-- code-outline format=1 -->
## real_main() · c9756346
- [kata_ctl::real_main()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L49-L109) <!-- co-type function --> ^co-aa041cc85a98
  - [let args = KataCtlCli::parse();](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L50) 解析命令行参数 <!-- co-type block --> ^co-97da60fb7187
  - [if args.show_default_config_paths {](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L52-L58) 展示默认的configuration.toml 路径 <!-- co-type block --> ^co-0e3c219a983f
    <!-- co-detail -->
    命令 执行，和输出如下
    ```sh
    #  /opt/kata/bin/kata-ctl --show-default-config-paths                                                                                                                            
    /etc/kata-containers/runtime-rs/configuration.toml
    /usr/share/defaults/kata-containers/runtime-rs/configuration.toml
    /opt/kata/share/defaults/kata-containers/runtime-rs/configuration.toml
    ```
    <!-- /co-detail -->
    - [kata_types::config::TomlConfig::get_default_config_file_list()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L53) <!-- co-type call --> [[Code/kata-containers/src/libs/kata-types/src/config/mod.rs#^co-bd52cfec95e94973|函数定义]] ^co-cc6b3a60ecba
  - [配置logger](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L62-L68) 配置logger <!-- co-type block --> ^co-d483445e6833
  - [kata_ctl::ops::factory_ops::handle_factory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L77) handle_factory() define <!-- co-style default arrow-up-right --> <!-- co-type call --> [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-3001b3870daa8886|函数定义]] ^co-88826e7951ae

<!-- code-outline format=1 -->
## kata-ctl · main() · c9756346
- [kata_ctl::main()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L111-L116) kata-ctl 工具的main函数 <!-- co-type function --> ^co-aa67b7dd5d4a
  - [kata_ctl::real_main()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/tools/kata-ctl/src/main.rs#L112) <!-- co-type call --> [[#^co-aa041cc85a98|函数定义]] ^co-0d26e34a5b12
