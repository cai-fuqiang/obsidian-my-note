# src/dragonball/src/api/v1/vmm_action.rs

<!-- code-outline format=1 -->
## VmmService · c9756346
- [dragonball::api::v1::vmm_action::VmmService](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/api/v1/vmm_action.rs#L374-L1257) <!-- co-type class --> ^co-2aeadae4946792c1
  - [dragonball::api::v1::vmm_action::VmmService::run_vmm_action()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/api/v1/vmm_action.rs#L393-L527) 从接收端取出请求，按动作分发并返回响应。 <!-- co-type function --> ^co-dispatch-vmm
    - [dragonball::api::v1::vmm_action::VmmService::save_microvm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/api/v1/vmm_action.rs#L420) x86_64 的 SaveMicrovm 分支 <!-- co-type call --> [[#^co-7a5292449d48|函数定义]] ^co-dispatch-save
  - [dragonball::api::v1::vmm_action::VmmService::save_microvm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/api/v1/vmm_action.rs#L631-L646) <!-- co-type function --> ^co-7a5292449d48
    - [dragonball::vm::Vm::save_microvm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/api/v1/vmm_action.rs#L639) <!-- co-type call --> [[Code/kata-containers/src/dragonball/src/vm/mod.rs#^co-e447960d4c0a|函数定义]] ^co-209fb1fd458b
