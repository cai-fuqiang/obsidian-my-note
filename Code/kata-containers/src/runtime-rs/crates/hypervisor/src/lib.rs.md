# src/runtime-rs/crates/hypervisor/src/lib.rs

<!-- code-outline format=1 -->
## trait hypervisor::Hypervisor · c9756346
- [trait hypervisor::Hypervisor](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L135-L205) <!-- co-type class --> <!-- co-archive symbol --> ^co-4bd6ac71e9776f07
  - [hypervisor::Hypervisor::prepare_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L137-L143) <!-- co-type block --> ^co-c4c0c6a09d7d3913
  - [hypervisor::Hypervisor::start_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L144) <!-- co-type block --> ^co-9ad27c7af7b9b43c
  - [hypervisor::Hypervisor::stop_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L145) <!-- co-type block --> ^co-337dca946d142448
  - [hypervisor::Hypervisor::wait_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L146) <!-- co-type block --> ^co-e82c0583cbbbb527
  - [hypervisor::Hypervisor::get_thread_ids()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L167) <!-- co-type block --> ^co-11ca9b9eea038a43
  - [hypervisor::Hypervisor::prepare_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L137-L143) <!-- co-type function --> ^co-0a222ce33097935f
  - [hypervisor::Hypervisor::start_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L144) 启动虚拟机 <!-- co-type function --> ^co-259c0b8eb3927f77
  - [hypervisor::Hypervisor::stop_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L145) 停止虚拟机 <!-- co-type function --> ^co-497f19631d1fb2b2
  - [hypervisor::Hypervisor::wait_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L146) ?待确认 <!-- co-type function --> ^co-6886f0dddc5383ed
  - [hypervisor::Hypervisor::pause_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L147) <!-- co-type block --> ^co-20bfe2cf321be808
    <!-- co-detail -->
    暂停虚拟机
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::save_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L148) <!-- co-type block --> ^co-f7cb4dc60d3402b1
    <!-- co-detail -->
    保存虚拟机状态(快照)
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::resume_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L149) <!-- co-type block --> ^co-37187ed3823fbc0d
    <!-- co-detail -->
    恢复虚拟机
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::resize_vcpu()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L150) <!-- co-type block --> ^co-66889644b8c6e299
    <!-- co-detail -->
    调整虚拟机vcpu规格
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::resize_memory()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L151) <!-- co-type block --> ^co-f5635dbfc50e2645
    <!-- co-detail -->
    调整虚拟机内存规格
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::add_device()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L154) <!-- co-type block --> ^co-47acaeed33620004
    <!-- co-detail -->
    增加设备(设备热插拔)
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::remove_device()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L155) <!-- co-type block --> ^co-ea6f5efb2c783c0f
    <!-- co-detail -->
    删除设备
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::update_device()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L156) <!-- co-type block --> ^co-3350177e4f141bb2
  - [hypervisor::Hypervisor::get_agent_socket()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L159) <!-- co-type block --> ^co-e656a5939aa061ec
  - [hypervisor::Hypervisor::disconnect()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L160) <!-- co-type block --> ^co-e72650407d0ef6bd
    <!-- co-detail -->
    断连 guest agent
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::hypervisor_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L161) <!-- co-type block --> ^co-44a376c1e06a4136
    <!-- co-detail -->
    获取 `HypervisorConfig`, 以`config.clone()` 的方式返回
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::network_queue_limit()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L164-L166) <!-- co-type function --> ^co-156ed6ee4c752b02
  - [hypervisor::Hypervisor::get_thread_ids()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L167) <!-- co-type function --> ^co-4b549baae9739f5e
  - [hypervisor::Hypervisor::get_pids()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L168) <!-- co-type block --> ^co-5646e2bda93a22ac
  - [hypervisor::Hypervisor::get_vmm_master_tid()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L169) <!-- co-type block --> ^co-5ed686406157a184
  - [hypervisor::Hypervisor::get_ns_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L170) <!-- co-type block --> ^co-ed70f5da3d38061b
  - [hypervisor::Hypervisor::cleanup()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L171) <!-- co-type block --> ^co-880bf817f5412f0f
  - [hypervisor::Hypervisor::check()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L172) <!-- co-type block --> ^co-2bfcbc64a7bc7f1a
  - [hypervisor::Hypervisor::get_jailer_root()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L173) <!-- co-type block --> ^co-636f08cfa9f5bdfc
  - [hypervisor::Hypervisor::save_state()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L174) <!-- co-type block --> ^co-12d85ec8091f3618
    <!-- co-detail -->
    这个不知道和 `save_vm()` 的区别是啥
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::capabilities()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L175) <!-- co-type block --> ^co-51dd092946755533
  - [hypervisor::Hypervisor::get_hypervisor_metrics()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L176) <!-- co-type block --> ^co-6f45adf6a13470bf
    <!-- co-detail -->
    这个也需要了解下
    <!-- /co-detail -->
  - [hypervisor::Hypervisor::set_capabilities()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L177) <!-- co-type block --> ^co-0abfcef37c2d5b41
  - [hypervisor::Hypervisor::set_guest_memory_block_size()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L178) <!-- co-type block --> ^co-bff355f2b6d8eff4
  - [hypervisor::Hypervisor::guest_memory_block_size()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L179) <!-- co-type block --> ^co-f50f7f0947e0f658
  - [hypervisor::Hypervisor::get_passfd_listener_addr()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L180) <!-- co-type block --> ^co-9f6df004e7e06aa1
  - [hypervisor::Hypervisor::set_rootless_user()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L182-L186) <!-- co-type function --> ^co-b1d9056b72442ef0
  - [hypervisor::Hypervisor::tdx_quote_socket_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L191-L193) <!-- co-type function --> ^co-de9d0ff652929b2d
  - [hypervisor::Hypervisor::resolve_vfio_device_pci_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L199-L204) <!-- co-type function --> ^co-2e3863f331d0fda4

<!-- code-outline format=1 -->
## 待归类 · c9756346
- [lib.rs:135](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/hypervisor/src/lib.rs#L135) 该trait定义了 Hypervisor 级别的接口 <!-- co-inbox pending --> <!-- co-type block --> ^co-6880dac3f5efca7e
