
| 一级目录                    |      占用 | 作用与本机实际内容                                                                                                                                                  |
| ----------------------- | ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `config/`               |  40 KiB | 服务配置，主要是 `config.toml`；还观察到编辑器交换文件 `.config.toml.swp`。                                                                                                     |
| `deps/`                 | 170 MiB | 安装的运行依赖：Firecracker、Guest 内核、OverlayBD 工具、regctl，以及 Guest 的 envd/tools 镜像。按组件和版本分目录。                                                                       |
| `firecracker-work/`     |  40 KiB | Firecracker 实例工作目录，承载 API socket，以及按需创建的磁盘运行配置、可写层等。当前 8 个 `agentenv-fc-*` 子目录，其中 2 个含 socket；不能按目录数推断正在运行的沙箱数。`managed-snapshots/` 用于发布或释放前的进程内快照产物，当前为空。 |
| `image-cache/`          | 154 MiB | 用户镜像解析、OCI 转换和 OverlayBD 读取所需的本地共享缓存；子目录见下表。                                                                                                               |
| `logs/`                 | 176 KiB | 当前有 `ublk-daemon.log`，用于块设备守护进程排障。服务主进程 stdout 由 systemd journal 收集；配置允许另行生成 Firecracker 串口日志，目前没有 `serial/`。                                              |
| `overlaybd/`            |  28 KiB | 生成的 OverlayBD 配置和 `overlaybd.log`；包括磁盘运行、内存快照、镜像转换和 resize 四份 global JSON 配置。实际块缓存位置由这些文件指向 `image-cache/`;                                                |
| `persisted-sandboxes/`  | 576 KiB | 暂停沙箱的持久化状态。`records.db/` 是 RocksDB 记录库；`artifacts/<sandbox-id>/<generation>/` 保存对应暂停代次的 VM、内存及磁盘状态。当前 `artifacts/` 为空；未打开数据库读取记录数量。                        |
| `secrets/`              |  12 KiB | `api-key` 用于 API 认证；`sandbox-access-token-hash-seed` 用于派生稳定的沙箱访问令牌。本次只查看文件名称与大小，没有读取内容。                                                                    |
| `snapshot-local-cache/` |  68 KiB | 在本机把已提交快照转换为可启动输入的缓存。当前 `runtime/<snapshot-id>/rootfs/image.json` 和 `memory/image.json` 共涉及 3 个 ID；这些是从仓库状态派生的运行配置。构建暂存和 OSS 下载产物也可按需放在该根目录下。              |
| `snapshot-store/`       | 390 MiB | POSIX 后端的持久快照仓库根，当前保留 `repository/`。与上面的 OSS 配置区别见开头说明。                                                                                                    |
| `template-builds/`      | 404 KiB | 模板构建会话的本地持久化 journal，使用 RocksDB；`CURRENT`、`MANIFEST-*`、`OPTIONS-*`、`LOG*` 是数据库文件。完成的模板/快照内容归快照仓库管理。                                                        |
| `ublk/`                 |  26 MiB | 当前仅有 `uvm-ublk-daemon` 可执行文件，且有进程使用它。该守护进程负责 ublk 块设备服务；日志在 `logs/`，默认 IPC socket 在 `/run/aenv/ublk-daemon.sock`。                                          |
`deps/` 的实际布局：

| 子目录                               | 作用                                                                                         |
| --------------------------------- | ------------------------------------------------------------------------------------------ |
| `firecracker/1.15.1-patch-v2/`    | `firecracker` VM 运行程序及 `cpu-template-helper`。                                              |
| `kernel/vmlinux-6.18/`            | `vmlinux.bin`，Guest 启动内核。版本来自目录名。                                                          |
| `overlaybd/bin/`、`overlaybd/etc/` | create/apply/commit/resize 工具及发行包配置；运行时生成配置另在顶层 `overlaybd/`。                              |
| `regctl/v0.11.5/`                 | OCI registry 镜像操作工具。                                                                       |
| `tools/0.1.1/`                    | 本机是 `image.json` 加一个约 80 MiB 的 `.commit` 层，用作 Guest 工具镜像。源码文档的 `tools.ext4` 描述不完全覆盖当前这种布局。 |

`image-cache/` 的全部现有子目录：

| 子目录               |      占用 | 作用                                                                                            |
| ----------------- | ------: | --------------------------------------------------------------------------------------------- |
| `commits/`        | 154 MiB | 按内容摘要存放完整 OverlayBD commit 层；可来自标准 OCI 转换，也可作为远端层下载落盘的位置。当前一个 digest 目录内有 `overlaybd.commit`。 |
| `configs/`        |  12 KiB | 镜像的 OverlayBD `image.json` 及启动环境、工作目录等元数据 sidecar。                                            |
| `indexes/`        |  12 KiB | OCI 源层/转换上下文到产出 commit 摘要和大小的索引，复用已完成的转换。                                                     |
| `metadata/`       | 428 KiB | 缓存元数据 RocksDB，记录对象关系、引用/持有状态等，服务于缓存生命周期与回收。                                                   |
| `remote-blocks/`  | 152 KiB | OverlayBD 远端按需读取缓存。当前可见 `premerged-index/` 中 12 个 `.pmidx` 合并索引文件。                            |
| `convert-blocks/` |   4 KiB | 离线 OCI 转换工具使用的独立块缓存，避免与运行时缓存共用；当前为空。                                                          |
| `staging/`        |   4 KiB | OCI 拉取、转换及导入缓存过程的临时工作目录；当前为空。                                                                 |
生成的配置还指向 `image-cache/memory-blocks` 和 `image-cache/resize-blocks`，分别供内存快照读取和 resize 使用；本次目录扫描中它们尚不存在。

`snapshot-store/repository/` 内：`catalog/records/` 是快照记录，`catalog/aliases/` 是名字到 ID 的映射，`snapshots/<id>/` 保存 `firecracker-manifest.json` 与 `vm_state.bin`，`managed-layers/` 保存共享的磁盘/内存
 commit 层，`snapshots/build-logs/` 保存构建日志记录。当前看到 3 个快照 ID 目录及 11 个 managed layer 文件。仅统计目录与文件，没有将它们判定为可恢复快照。

理解各类状态时，分别看：`firecracker-work` 中的运行中状态、`persisted-sandboxes` 中的暂停恢复状态、快照仓库中的已提交模板/快照，以及 `snapshot-local-cache` 中生成的本机启动输入。它们的生命周期不同。


* `/var/lib/aenv/overlaybd/mem-overlaybd-global.json`: 保存mem-overlayBD的全局配置。