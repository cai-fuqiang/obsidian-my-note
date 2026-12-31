# src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs

<!-- code-outline format=1 -->
## TemplateVm · c9756346
- [virt_container::factory::vm::TemplateVm](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L29-L339) <!-- co-type class --> ^co-60cf629d5c3894de
  - [virt_container::factory::vm::TemplateVm::new_hypervisor()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L113-L145) <!-- co-type function --> ^co-d10b5f406fcf
    - [Dragonball::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L134) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/mod.rs#^co-c79a28091df1485c|函数定义]] ^co-1ddb191b4b9af9a3
  - [virt_container::factory::vm::TemplateVm::new_agent()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L148-L159) <!-- co-type function --> ^co-3dcb3b55d75e
  - [virt_container::factory::vm::TemplateVm::new_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L185-L279) <!-- co-type function --> ^co-917fa28569da
    - [virt_container::factory::vm::TemplateVm::new_hypervisor()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L190) <!-- co-type call --> [[#^co-d10b5f406fcf|函数定义]] ^co-0fc4bbd83b37
    - [virt_container::factory::vm::TemplateVm::new_agent()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L194) <!-- co-type call --> [[#^co-3dcb3b55d75e|函数定义]] ^co-d1a1cd0ef477
  - [virt_container::factory::vm::TemplateVm::pause()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L326-L328) <!-- co-type function --> ^co-90e37e6aaa829925
  - [virt_container::factory::vm::TemplateVm::save()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L331-L333) <!-- co-type function --> ^co-046a15a280eb
    - [<hypervisor::dragonball::Dragonball as Hypervisor>::save_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L332) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/mod.rs#^co-131cf505aec45335|函数定义]] ^co-35256971b898

<!-- code-outline format=1 -->
## VmConfig · c9756346
- [virt_container::factory::vm::VmConfig](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L54-L93) <!-- co-type class --> ^co-91d4a68bf0b69366
  - [virt_container::factory::vm::VmConfig::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L70-L92) 从 `TomlConfig`实例化 `VmConfig` <!-- co-type function --> ^co-bccea3d1b415
    - [VmConfig {,,,,}](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#L86-L91) 这个需要看下rust 语法，如何实例化这些成员 <!-- co-type block --> <!-- co-status todo --> ^co-ddd1924de12f
