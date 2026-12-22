# OverlayFS 硬链接补丁走读记录

审查对象为 `157e0be2575b`，基线为 `355f76d45b4b`。原始故障与跟踪见 [[02-overlayfs-stateFD-debug]]。以下两项待修。

## 1. index=on 重新挂载后，只有 lower 名字的硬链接仍可返回 ESTALE

在 test_m 的两个 lower 硬链接 a、b 中，只写 a，使内容变为 modified。b 能读到 modified，此时 upper 中没有名为 b 的目录项。卸载并按相同配置挂载 OverlayFS，先打开并持有 a，再读取 b；此时两者仍指向同一 inode。通过 merged 路径用新文件覆盖 a，随后读取 b 两次。

| 模块与 upper | b 的结果 |
| --- | --- |
| 原模块，FUSE，timeout=0 | 两次均为 errno 116 |
| 157e0be2575b，FUSE，timeout=0 | 两次均为 errno 116 |
| 原模块，ext4 | 两次均读到 modified |

`ovl_lookup_layers()` 能找到 b 的 index entry，但只有具名 upper alias 才会传入 `oip.dentry`。先查 a 时 inode 已经保留了 upper/a，随后重新校验 b 便可能使用被覆盖的 a。之前通过的 indexed link-up 用例写过 b，覆盖的是 b 已经取得具名 upper alias 的情况。

测试机日志目录为 `/var/tmp/ovl-review.swMjFs4w/`，对应 `baseline.log`、`patched.log` 和 `ext4.log`。

## 2. 强制重校验失败后，慢路径可能重新接受 upper 旧缓存

此项依据源码走读，尚待运行用例确认。FUSE 在 entry TTL 尚未过期时也会响应 LOOKUP_REVAL、LOOKUP_EXCL 或 LOOKUP_RENAME_TARGET 进行强制查询。若 FUSE 判定目录项无效并返回 0，补丁的 named_alias 分支在 REF-walk 直接返回 0。VFS 随后失效 overlay dentry，刚刚被否决的 upper dentry 可能仍在哈希表中。`ovl_lookup_positive_unlocked()` 经 `lookup_one_unlocked()` 以 flags=0 查 upper，可能命中尚在 TTL 内的旧项。

回归用例需要证明强制查询实际发生，且其无效结果在慢路径得到处理。仅缩短 TTL 不能区分这条路径。

## 每个 overlay dentry 的私有状态

提交 `0af950f57fef`（ovl: move ovl_entry into ovl_inode）把共享的 lower stack 移入 inode，原先每个 dentry 只需保留 flags。原实现把 d_fsdata 字段本身当作位图。157e0be2575b 把位图迁到显式清零的 d_time，用 d_fsdata 保存可选的重校验引用。这个引用可以因名字而异；inode 里的 upper dentry 仍由所有硬链接共享。

另一种表示是让 d_fsdata 指向包含 flags 和 reval_upper 的私有结构。它能清楚表达引用的用途，但若每个 dentry 都分配，会给普通项和负项增加分配成本。两种表示都要说明 index-only 到具名 upper alias 的转换以及并发读取时旧引用的生命周期。具体表示待设计讨论后决定。

## 新 worktree 修复与验证

分支 `codex/ovl-index-reval`，修订后提交 `9fd4aad33048`。原工作区的补丁版本为 `157e0be2575b`。本次沿用上一版的 flags 布局。

| test_m 上的断言 | 157e0be2575b | 9fd4aad33048 |
| --- | --- | --- |
| index=on 重新挂载，覆盖 a 后读取仍只有 lower 名字的 b，再写 b 触发 link-up | 读 b 返回 ESTALE | 读取和 link-up 均通过 |
| 长 TTL 时令 passthrough_ll 的 LOOKUP 无法打开 O_PATH fd，独占创建已有硬链接 | 慢路径复用了缓存，返回 EEXIST | 重新查 upper，返回 daemon 的 EMFILE；恢复 fd 限制后仍能读取旧内容 |

`test_m:/var/tmp/ovl-reval-v2.dy5kJN3P/` 保存了 `v1.log`、`final-targets.log`、`final-matrix.log`。最终矩阵 8 组共 64 个功能用例通过，原模块已恢复。重复并发压测时另见 link() 偶发 ENOENT，在旧补丁、新补丁以及绕过 OverlayFS 的直接 FUSE 挂载上均观察到，原因尚未定位；对应 `v1-repeat.log`、`v2-repeat.log`、`direct-stress.log`。
