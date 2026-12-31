# Kata Containers · Rust 源码阅读

以本地提交 `c9756346` 为准。先看下方的函数索引，或按问题进入流程。流程记录源码推导，未采集运行时调用栈。

[[#从 factory init 到模板创建|命令入口]] · [[#模板池如何选择目录|目录选择]] · [[#准备模板文件并保存虚拟机|模板创建]] · [[#从 Hypervisor 跟到快照文件|快照写入]] · [[#vCPU 启动与状态机|vCPU 启动]] · [[#如何列出默认配置路径|默认配置]]

## 从命令行创建虚拟机模板

- 命令入口　[[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-aa67b7dd5d4a|main()]] → [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-aa041cc85a98|real_main()]] → [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-3001b3870daa8886|handle_factory()]]
- 参数与资源覆盖　[[Code/kata-containers/src/tools/kata-ctl/src/args.rs#^co-1d381254c931|FactoryArgs]] · [[Code/kata-containers/src/tools/kata-ctl/src/args.rs#^co-0acbdcb040fa1945|FactorySubCommand]] · FactoryArgs::[[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-23bc2c6c1be6|apply_size()]]
- 默认配置路径　TomlConfig::[[Code/kata-containers/src/libs/kata-types/src/config/mod.rs#^co-bd52cfec95e94973|get_default_config_file_list()]] · [[Code/kata-containers/src/libs/kata-types/src/config/default.rs#^co-1415fa5f90f7|DEFAULT_RUNTIME_CONFIGURATIONS]]
- 工厂初始化　[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-7dee9d6237b1e81d|init_factory_command()]] → [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-d11e0db9af84|validate_factory_config()]] → FactoryConfig::[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-74b53f1490c9|new()]]
- 模板路径　[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-6a866f410938|template_path()]] → [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-3d99073035ce|vm_config_value()]]
- 创建模板　[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-05900d45fa24f6d8|new_factory()]] → Template::[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-07acadbc1fc7b039|create()]] → Template::[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-442015327d89|save_to_template()]]
- 虚拟机配置与创建　VmConfig::[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-bccea3d1b415|new()]] · TemplateVm::[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-917fa28569da|new_vm()]] · TemplateVm::[[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-046a15a280eb|save()]]

### 从 factory init 到模板创建

<!-- co-ref flow v=2 id=flow-factory-init -->
- > 源码推导 · 执行 kata-ctl factory init，假设配置有效且启用了模板。
- [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-aa67b7dd5d4a|main()]] <!-- co-step id=step-factory-init-aa67b7 -->
  - [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-0d26e34a5b12|L112 调用 real_main()]] <!-- co-step id=step-factory-init-0d26e3 -->
    - [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-aa041cc85a98|real_main()]] <!-- co-step id=step-factory-init-aa041c -->
      - [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-97da60fb7187|解析命令行参数]] <!-- co-step id=step-factory-init-97da60 -->
      - [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-88826e7951ae|L77 调用 handle_factory()]] <!-- co-step id=step-factory-init-88826e -->
        - [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-3001b3870daa8886|handle_factory()]] <!-- co-step id=step-factory-init-3001b3 -->
          - [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-7161666e0902|加载运行时配置]] <!-- co-step id=step-factory-init-716166 -->
            > 指定 --config 时加载对应文件，否则走默认配置。
          - [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-a75097d21d14|L27 调用 FactoryArgs::apply_size()]] <!-- co-step id=step-factory-init-a75097 -->
            - [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-23bc2c6c1be6|FactoryArgs::apply_size()]] <!-- co-step id=step-factory-init-23bc2c -->
              - [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-9f460103940b|检查 template_pool 与资源覆盖选项]] <!-- co-step id=step-factory-init-9f4601 -->
                > 未配置模板池时，不能用 --cpus 或 --memory-mib 覆盖规格。
          - [[Code/kata-containers/src/tools/kata-ctl/src/ops/factory_ops.rs#^co-76062f056e46|L33 调用 init_factory_command()]] <!-- co-step id=step-factory-init-76062f -->
            > 只跟踪 Init 分支。
            - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-7dee9d6237b1e81d|init_factory_command()]] <!-- co-step id=step-factory-init-7dee9d -->
              - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-f8a7b7c80e0f|L124 调用 validate_factory_config()]] <!-- co-step id=step-factory-init-f8a7b7 -->
                - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-d11e0db9af84|validate_factory_config()]] <!-- co-step id=step-factory-init-d11e0d -->
                  > 构造配置并检查模板开关。目录的计算过程见下一节。
              - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-a5c7f0bece4d804d|L126 调用 new_factory()]] <!-- co-step id=step-factory-init-a5c7f0 -->
                > fetch_only 为 false，走创建路径。
                - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-05900d45fa24f6d8|new_factory()]] <!-- co-step id=step-factory-init-05900d -->
                  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-c0766bbca948c3c4|L170 调用 Template::create()]] <!-- co-step id=step-factory-init-c0766b -->
                    - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-07acadbc1fc7b039|Template::create()]] <!-- co-step id=step-factory-init-07acad -->
<!-- /co-ref -->

### 模板池如何选择目录

<!-- co-ref flow v=2 id=flow-factory-pool -->
- > 源码推导 · 已配置 template_pool。要判断两组规格是否共用目录，先看哪些配置进入了计算。
- [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-d11e0db9af84|validate_factory_config()]] <!-- co-step id=step-factory-pool-d11e0d -->
  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-99ec144cbce8|L114 调用 FactoryConfig::new()]] <!-- co-step id=step-factory-pool-99ec14 -->
    - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-74b53f1490c9|FactoryConfig::new()]] <!-- co-step id=step-factory-pool-74b53f -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-17068ffaecad|L51 调用 VmConfig::new()]] <!-- co-step id=step-factory-pool-17068f -->
        - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-bccea3d1b415|VmConfig::new()]] <!-- co-step id=step-factory-pool-bccea3 -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-1dee8742435b|L55 调用 template_path()]] <!-- co-step id=step-factory-pool-1dee87 -->
        - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-6a866f410938|template_path()]] <!-- co-step id=step-factory-pool-6a866f -->
          - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-cbdec7ab968a|检查模板池配置]] <!-- co-step id=step-factory-pool-cbdec7 -->
            > 若未配置模板池，这里直接返回 template_path。
          - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-f5a0e11ebd0d|要求使用绝对路径]] <!-- co-step id=step-factory-pool-f5a0e1 -->
          - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-a78baa54a5ed|L80 调用 vm_config_value()]] <!-- co-step id=step-factory-pool-a78baa -->
            - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-3d99073035ce|vm_config_value()]] <!-- co-step id=step-factory-pool-3d9907 -->
              - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-f43f2940f15b|归一化模板配置]] <!-- co-step id=step-factory-pool-f43f29 -->
                > 将 vCPU 数向上取整，清零 CPU 和内存开销，并重置 factory 配置。
          - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-95f8d61f5cc2|对配置对象排序]] <!-- co-step id=step-factory-pool-95f8d6 -->
          - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-pool-key|生成模板子目录名]] <!-- co-step id=step-factory-pool-pool-key -->
            > 在模板池下使用 vm- 加配置摘要。
<!-- /co-ref -->

### 准备模板文件并保存虚拟机

<!-- co-ref flow v=2 id=flow-prepare-template -->
- > 源码推导 · 模板尚不存在，沿创建成功的路径看临时虚拟机何时暂停、保存和销毁。
- [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-07acadbc1fc7b039|Template::create()]] <!-- co-step id=step-prepare-template-07acad -->
  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-c243307bab83|L67 调用 Template::new()]] <!-- co-step id=step-prepare-template-c24330 -->
    - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-9a4c7ad81927|Template::new()]] <!-- co-step id=step-prepare-template-9a4c7a -->
  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-668aac262511|检查模板是否已存在]] <!-- co-step id=step-prepare-template-668aac -->
    - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-343703ead12a|L69 调用 Template::template_vm_exists()]] <!-- co-step id=step-prepare-template-343703 -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-1fc2666f2381|Template::template_vm_exists()]] <!-- co-step id=step-prepare-template-1fc266 -->
        > 如果文件已齐备，创建流程会报错退出。
  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-f04a61665973|L76 调用 Template::prepare_template_files()]] <!-- co-step id=step-prepare-template-f04a61 -->
    - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-dae8c8a86e1e1815|Template::prepare_template_files()]] <!-- co-step id=step-prepare-template-dae8c8 -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-54f1a09c1c93|挂载 tmpfs]] <!-- co-step id=step-prepare-template-54f1a0 -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-67719c858719|创建内存文件并设置长度]] <!-- co-step id=step-prepare-template-67719c -->
        > 这里设置文件长度。实际内存数据由 Dragonball 在保存阶段写入。
  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-aa31dd5889b8|L78 调用 Template::save_to_template()]] <!-- co-step id=step-prepare-template-aa31dd -->
    - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-442015327d89|Template::save_to_template()]] <!-- co-step id=step-prepare-template-442015 -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-6e56c2a8fc69|L200 调用 Template::prepare_vm_config()]] <!-- co-step id=step-prepare-template-6e56c2 -->
        - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-435925e4ca8e|Template::prepare_vm_config()]] <!-- co-step id=step-prepare-template-435925 -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-d46397e09981|L201 调用 TemplateVm::new_vm()]] <!-- co-step id=step-prepare-template-d46397 -->
        - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-917fa28569da|TemplateVm::new_vm()]] <!-- co-step id=step-prepare-template-917fa2 -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-a58dfecc7a71|等待 agent 清理连接]] <!-- co-step id=step-prepare-template-a58dfe -->
        > 断开 agent 连接后等待清理。
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-18c00d3169e7|L219 调用 TemplateVm::pause()]] <!-- co-step id=step-prepare-template-18c00d -->
        - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-90e37e6aaa829925|TemplateVm::pause()]] <!-- co-step id=step-prepare-template-90e37e -->
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-ad59fb11c9dc|L220 调用 TemplateVm::save()]] <!-- co-step id=step-prepare-template-ad59fb -->
        - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-046a15a280eb|TemplateVm::save()]] <!-- co-step id=step-prepare-template-046a15 -->
          > 下节从这里进入 Dragonball。
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-3536a7fd26f6|销毁临时虚拟机]] <!-- co-step id=step-prepare-template-3536a7 -->
        > 创建临时虚拟机后，即使断连、暂停或保存失败，也会尝试清理。
  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-call-write-config|L81 调用 Template::save_vm_config()]] <!-- co-step id=step-prepare-save-cfg -->
    - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-write-config|Template::save_vm_config()]] <!-- co-step id=step-prepare-cfg -->
      > 保存成功后写入用于匹配模板的配置。
      - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#^co-call-config-value|L98 调用 vm_config_value()]] <!-- co-step id=step-prepare-normalize -->
        - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-3d99073035ce|vm_config_value()]] <!-- co-step id=step-prepare-config-value -->
<!-- /co-ref -->

## 从 Hypervisor 跟到快照文件

1. Dragonball::[[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/mod.rs#^co-131cf505aec45335|save_vm()]] → DragonballInner::[[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/inner_hypervisor.rs#^co-def80210d301|save_vm()]] → VmmInstance::[[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/vmm_instance.rs#^co-1a47e7b3c9fb|save_microvm()]]
2. VmmService::[[Code/kata-containers/src/dragonball/src/api/v1/vmm_action.rs#^co-7a5292449d48|save_microvm()]] → Vm::[[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-e447960d4c0a|save_microvm()]] → Vm::[[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-7cb61e1acd81|save_microvm_paused()]]
3. 暂停后的状态保存　VcpuManager::[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-d8c9954385b5d82a|save_state()]] · AddressSpaceMgr::[[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-25064be56fac|save_state()]] · MicrovmState::[[Code/kata-containers/src/dragonball/src/snapshot/mod.rs#^co-bca0c936ce8e|save_to_file()]]

内存文件保存各区域的内容，状态文件记录恢复所需的元数据。两者的分界在 AddressSpaceMgr::[[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-25064be56fac|save_state()]]。

<!-- co-ref flow v=2 id=flow-dragonball-save -->
- > 源码推导 · x86_64 上选择 Dragonball，模板虚拟机已经暂停。请求发送端与 VMM 接收端分列两段。
- [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-046a15a280eb|TemplateVm::save()]] <!-- co-step id=step-dragonball-save-046a15 -->
  - [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-35256971b898|L332 调用 Dragonball::save_vm()]] <!-- co-step id=step-dragonball-save-352569 -->
    > 本次选择 Dragonball 的 Hypervisor 实现。
    - [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/mod.rs#^co-131cf505aec45335|Dragonball::save_vm()]] <!-- co-step id=step-dragonball-save-131cf5 -->
      - [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/mod.rs#^co-f27b0890cb7b|L136 调用 DragonballInner::save_vm()]] <!-- co-step id=step-dragonball-save-f27b08 -->
        - [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/inner_hypervisor.rs#^co-def80210d301|DragonballInner::save_vm()]] <!-- co-step id=step-dragonball-save-def802 -->
          > 检查内存文件和设备状态文件路径。
          - [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/inner_hypervisor.rs#^co-2c013b57b62f|L105 调用 VmmInstance::save_microvm()]] <!-- co-step id=step-dragonball-save-2c013b -->
            - [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/vmm_instance.rs#^co-1a47e7b3c9fb|VmmInstance::save_microvm()]] <!-- co-step id=step-dragonball-save-1a47e7 -->
              - [[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/dragonball/vmm_instance.rs#^co-59c7108a2e3d|L389 发送 SaveMicrovm 请求]] <!-- co-step id=step-dragonball-save-59c710 -->
                > 通过同步请求发送两个文件路径。
- [[Code/kata-containers/src/dragonball/src/api/v1/vmm_action.rs#^co-dispatch-vmm|VmmService::run_vmm_action()]] <!-- co-step id=step-dragonball-save-dispatch-vmm -->
  > 切到 VMM 接收端，按请求类型分发。
  - [[Code/kata-containers/src/dragonball/src/api/v1/vmm_action.rs#^co-dispatch-save|L420 调用 VmmService::save_microvm()]] <!-- co-step id=step-dragonball-save-dispatch-save -->
    - [[Code/kata-containers/src/dragonball/src/api/v1/vmm_action.rs#^co-7a5292449d48|VmmService::save_microvm()]] <!-- co-step id=step-dragonball-save-7a5292 -->
      - [[Code/kata-containers/src/dragonball/src/api/v1/vmm_action.rs#^co-209fb1fd458b|L639 调用 Vm::save_microvm()]] <!-- co-step id=step-dragonball-save-209fb1 -->
        - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-e447960d4c0a|Vm::save_microvm()]] <!-- co-step id=step-dragonball-save-e44796 -->
          - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-c7e59273cfb3|L1158 调用 Vm::instance_state()]] <!-- co-step id=step-dragonball-save-c7e592 -->
            > 初始状态为 Paused，保存后无需恢复运行。
          - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-0c082f072e51|L1168 调用 Vm::save_microvm_paused()]] <!-- co-step id=step-dragonball-save-0c082f -->
            - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-7cb61e1acd81|Vm::save_microvm_paused()]] <!-- co-step id=step-dragonball-save-7cb61e -->
              - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-524ce67bbe45|L1218 调用 Vm::vcpu_manager()]] <!-- co-step id=step-dragonball-save-524ce6 -->
                - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-991c95fd7010|Vm::vcpu_manager()]] <!-- co-step id=step-dragonball-save-991c95 -->
              - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-save-vcpus|L1218 调用 VcpuManager::save_state()]] <!-- co-step id=step-dragonball-save-save-vcpus -->
                > 同一行中先取得管理器，再由管理器收集状态。
                - [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-d8c9954385b5d82a|VcpuManager::save_state()]] <!-- co-step id=step-dragonball-save-d8c995 -->
              - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-43050d52d05a|L1295 调用 AddressSpaceMgr::save_state()]] <!-- co-step id=step-dragonball-save-43050d -->
                - [[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-25064be56fac|AddressSpaceMgr::save_state()]] <!-- co-step id=step-dragonball-save-25064b -->
                  - [[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-8dfcdc0ec3c3|file.seek(0)]] <!-- co-step id=step-dragonball-save-8dfcdc -->
                  - [[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-mem-truncate|清空内存文件]] <!-- co-step id=step-dragonball-save-mem-truncate -->
                  - [[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-mem-regions|逐区域写入内存并记录偏移]] <!-- co-step id=step-dragonball-save-mem-regions -->
                    > 依次写入各区域的完整内容。这里记录偏移，供恢复时定位。
              - [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-9a13509f4e87|L1304 调用 MicrovmState::save_to_file()]] <!-- co-step id=step-dragonball-save-9a1350 -->
                - [[Code/kata-containers/src/dragonball/src/snapshot/mod.rs#^co-bca0c936ce8e|MicrovmState::save_to_file()]] <!-- co-step id=step-dragonball-save-bca0c9 -->
                  > 将含 vCPU、KVM、设备及内存区域描述的状态写入 JSON 文件并刷新缓冲区。
<!-- /co-ref -->

## vCPU 启动与状态机

VcpuManager::[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-7caf5a91446dd1a2|start_vcpu()]] → Vcpu::[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-d512f4efbe5f|start_threaded()]] → Vcpu::[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-eccb509f10dc|run()]] → StateMachine::[[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-d1a700c972ed|run()]]

相关类型　[[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-a6414eea8c0f3906|VcpuManager]] · [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-ff8bd8c6c88d70fa|VcpuInfo]] · [[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-756e55a091551284|StateMachine]] · [[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-fbc020892dbe|StateFn<T>]]

<!-- co-ref flow v=2 id=flow-vcpu-start -->
- > 源码推导 · 选取一个已创建的 vCPU，跟踪启动线程到执行第一个状态处理函数的过程。
- [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-7caf5a91446dd1a2|VcpuManager::start_vcpu()]] <!-- co-step id=step-vcpu-start-7caf5a -->
  - [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_manager.rs#^co-38a4b2ea52e3|L703 调用 Vcpu::start_threaded()]] <!-- co-step id=step-vcpu-start-38a4b2 -->
    - [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-d512f4efbe5f|Vcpu::start_threaded()]] <!-- co-step id=step-vcpu-start-d512f4 -->
      > 创建线程，初始化线程局部数据，等待屏障放行。
      - [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-7812d72c43b6|L468 调用 Vcpu::run()]] <!-- co-step id=step-vcpu-start-7812d7 -->
        > 这里已经在新线程中执行。
        - [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-eccb509f10dc|Vcpu::run()]] <!-- co-step id=step-vcpu-start-eccb50 -->
          - [[Code/kata-containers/src/dragonball/src/vcpu/vcpu_impl.rs#^co-ecf605a026b0|L676 调用 StateMachine::run()]] <!-- co-step id=step-vcpu-start-ecf605 -->
            > 初始状态处理函数为 Self::paused。
            - [[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-d1a700c972ed|StateMachine::run()]] <!-- co-step id=step-vcpu-start-d1a700 -->
              - [[Code/kata-containers/src/dragonball/src/vcpu/sm.rs#^co-4cc69999933f|循环执行状态处理函数]] <!-- co-step id=step-vcpu-start-4cc699 -->
                > 每轮执行当前处理函数，用返回的状态机进入下一轮，直到 end_state 为真。
<!-- /co-ref -->

## 如何列出默认配置路径

<!-- co-ref flow v=2 id=flow-default-paths -->
- > 源码推导 · 单独执行 kata-ctl --show-default-config-paths。打印路径后返回，不进入模板创建流程。
- [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-aa041cc85a98|real_main()]] <!-- co-step id=step-default-paths-aa041c -->
  - [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-0e3c219a983f|检查 --show-default-config-paths]] <!-- co-step id=step-default-paths-0e3c21 -->
    - [[Code/kata-containers/src/tools/kata-ctl/src/main.rs#^co-cc6b3a60ecba|L53 调用 TomlConfig::get_default_config_file_list()]] <!-- co-step id=step-default-paths-cc6b3a -->
      - [[Code/kata-containers/src/libs/kata-types/src/config/mod.rs#^co-bd52cfec95e94973|TomlConfig::get_default_config_file_list()]] <!-- co-step id=step-default-paths-bd52cf -->
        - [[Code/kata-containers/src/libs/kata-types/src/config/mod.rs#^co-8d2b5bda3086|L348 读取默认配置列表]] <!-- co-step id=step-default-paths-8d2b5b -->
          - [[Code/kata-containers/src/libs/kata-types/src/config/default.rs#^co-1415fa5f90f7|DEFAULT_RUNTIME_CONFIGURATIONS]] <!-- co-step id=step-default-paths-1415fa -->
<!-- /co-ref -->
