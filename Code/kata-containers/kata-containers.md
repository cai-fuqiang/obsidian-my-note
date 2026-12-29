# Kata Containers · Rust 源码阅读

笔记对应本地源码提交 `c9756346`。点击下面的入口打开原节点，再用调用点旁的箭头逐层展开。点方法名可读源码，点行号可回到对应的定义笔记。

## 从命令行创建虚拟机模板

- 命令入口　[[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-aa67b7dd5d4a|main()]] → [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-aa041cc85a98|real_main()]] → [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-3001b3870daa8886|handle_factory()]]
- 参数与资源覆盖　[[Code/kata-containers/src/tools/kata-ctl/src/args.rs#^co-1d381254c931|FactoryArgs]] · [[Code/kata-containers/src/tools/kata-ctl/src/args.rs#^co-0acbdcb040fa1945|FactorySubCommand]] · [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-23bc2c6c1be6|FactoryArgs::apply_size()]]
- 默认配置路径　[[Code/kata-containers/src/libs/kata-types/src/config/mod.rs#^co-bd52cfec95e94973|TomlConfig::get_default_config_file_list()]] · [[Code/kata-containers/src/libs/kata-types/src/config/default.rs#^co-1415fa5f90f7|DEFAULT_RUNTIME_CONFIGURATIONS]]
- 工厂初始化　[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-7dee9d6237b1e81d|init_factory_command()]] → [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-d11e0db9af84|validate_factory_config()]] → [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-74b53f1490c9|FactoryConfig::new()]]
- 模板路径　[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-6a866f410938|template_path()]] → [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-3d99073035ce|vm_config_value()]]
- 创建模板　[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-05900d45fa24f6d8|new_factory()]] → [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-07acadbc1fc7b039|Template::create()]] → [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-442015327d89|Template::save_to_template()]]
- 虚拟机配置与创建　[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-bccea3d1b415|VmConfig::new()]] · [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-917fa28569da|TemplateVm::new_vm()]] · [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-046a15a280eb|TemplateVm::save()]]

## 从 Hypervisor 跟到快照文件

1. [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/mod.rs#^co-131cf505aec45335|Dragonball::save_vm()]] → [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/inner_hypervisor.rs#^co-def80210d301|DragonballInner::save_vm()]] → [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/vmm_instance.rs#^co-1a47e7b3c9fb|VmmInstance::save_microvm()]]
2. [[Code/kata-containers/src/dragonball/src/api/v1/vmm_action.rs#^co-7a5292449d48|VmmService::save_microvm()]] → [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-e447960d4c0a|Vm::save_microvm()]] → [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-7cb61e1acd81|Vm::save_microvm_paused()]]
3. 暂停后的状态保存　[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-d8c9954385b5d82a|VcpuManager::save_state()]] · [[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-25064be56fac|AddressSpaceMgr::save_state()]] · [[Code/kata-containers/src/dragonball/src/snapshot/mod.rs#^co-bca0c936ce8e|MicrovmState::save_to_file()]]

## vCPU 启动与状态机

[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-7caf5a91446dd1a2|VcpuManager::start_vcpu()]] → [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-d512f4efbe5f|Vcpu::start_threaded()]] → [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-eccb509f10dc|Vcpu::run()]] → [[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-d1a700c972ed|StateMachine::run()]]

相关类型　[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-a6414eea8c0f3906|VcpuManager]] · [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-ff8bd8c6c88d70fa|VcpuInfo]] · [[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-756e55a091551284|StateMachine]] · [[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-fbc020892dbe|StateFn<T>]]
