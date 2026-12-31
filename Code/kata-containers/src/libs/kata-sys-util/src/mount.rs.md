# src/libs/kata-sys-util/src/mount.rs

<!-- code-outline format=1 -->
## kata_sys_util::mount::umount2() · c9756346
- [kata_sys_util::mount::umount2()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-sys-util/src/mount.rs#L915-L921) <!-- co-type function --> <!-- co-group co-56b20ed6660e032a --> ^co-7629058afa883ae8
  - [if lazy_umount](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-sys-util/src/mount.rs#L917-L919) 如果是lazy_umount 为真，则在mnt flags 上置位 MNT_DETACH <!-- co-type block --> <!-- co-status draft --> ^co-18fa88246f7c5097
    <!-- co-detail -->
    `MNT_DEATCH`可以让所有占用挂载点的进程释放占用后，自动umount。
    <!-- /co-detail -->

<!-- code-outline format=1 -->
## kata_sys_util::mount::umount_all() · c9756346
- [kata_sys_util::mount::umount_all()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-sys-util/src/mount.rs#L893-L912) <!-- co-type function --> <!-- co-group co-343b9fe89bdd82f6 --> ^co-7112bab9b4a9d872
  - [umount2()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/libs/kata-sys-util/src/mount.rs#L899) <!-- co-type call --> [[#^co-7629058afa883ae8|函数定义]] ^co-2f373c8327cc4f2b
trait hypervisor::[[Code/kata-containers/src/runtime-rs/crates/hypervisor/src/lib.rs#^co-4bd6ac71e9776f07|Hypervisor]]
