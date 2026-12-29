# src/dragonball/src/vm/mod.rs

<!-- code-outline format=1 -->
## Vm · c9756346
- [dragonball::vm::Vm](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L191-L1401) <!-- co-type class --> ^co-6b41982665157cb9
  - [dragonball::vm::Vm::instance_state()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L399-L406) <!-- co-type function --> ^co-11649e620551
  - [dragonball::vm::Vm::vcpu_manager()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L498-L505) <!-- co-type function --> ^co-991c95fd7010
  - [dragonball::vm::Vm::resume_all_vcpus_with_downtime()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L522-L542) <!-- co-type function --> ^co-5b48f611faa4
  - [dragonball::vm::Vm::save_microvm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1148-L1196) <!-- co-type function --> ^co-e447960d4c0a
    - [msr_list = kvm.supported_msrs()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1156) 获取 当前kvm 支持的`msr` 列表 <!-- co-type block --> ^co-6b774e057305
    - [dragonball::vm::Vm::instance_state()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1158-L1166) 获取 当前实例的 `InstanceState` <!-- co-type call --> [[#^co-11649e620551|函数定义]] ^co-c7e59273cfb3
      <!-- co-detail -->
      这里为什么要获取`InstanceState`呢，因为这里想做做一个通用的流程。如果是`Running` 状态，先将虚拟机暂停，然后在打完快照后，将虚拟机恢复。

      > [!note] 不过目前调用该流程的只有通过`kata-ctl`打template，该流程会将虚拟机暂停
      <!-- /co-detail -->
    - [dragonball::vm::Vm::save_microvm_paused()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1168-L1173) <!-- co-type call --> [[#^co-7cb61e1acd81|函数定义]] ^co-0c082f072e51
    - [dragonball::vm::Vm::resume_all_vcpus_with_downtime()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1175) <!-- co-type call --> [[#^co-5b48f611faa4|函数定义]] ^co-08572c67877e
  - [dragonball::vm::Vm::save_microvm_paused()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1208-L1306) <!-- co-type function --> ^co-7cb61e1acd81
    - [dragonball::vm::Vm::vcpu_manager()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1218) <!-- co-type call --> [[#^co-991c95fd7010|函数定义]] ^co-524ce67bbe45
    - [address_space.save_state()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1295) <!-- co-type call --> [[Code/kata-containers/src/dragonball/src/address_space_manager.rs#^co-25064be56fac|函数定义]] ^co-43050d52d05a
    - [dragonball::snapshot::MicrovmState::save_to_file()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vm/mod.rs#L1304) <!-- co-type call --> [[Code/kata-containers/src/dragonball/src/snapshot/mod.rs#^co-bca0c936ce8e|函数定义]] ^co-9a13509f4e87
