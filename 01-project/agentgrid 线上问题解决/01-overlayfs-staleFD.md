---
share_link: https://39.107.100.184:3001/8zuhz1av#l/6fadXgJa2Kgi8OjCYx1g
share_updated: 2026-12-18T15:28:06+08:00
---
# 复现方式

在kata 容器中，使用 下面脚本:
```sh
mkdir -p /root/hardlink-test
cd /root/hardlink-test

echo old > file.txt
ln file.txt link1.txt

ls -li

echo new > tmp.txt
mv -f tmp.txt file.txt

ls -li

cat file.txt
cat link1.txt

sleep 5

cat link1.txt
rm link1.txt
```

执行过程中会报错:
```sh
/host-pvm # sh replay.sh
total 8
72057594037927971 -rw-r--r--    2 root     root             4 Dec 16 06:13 file.txt
72057594037927971 -rw-r--r--    2 root     root             4 Dec 16 06:13 link1.txt
ls: ./link1.txt: Stale file handle
total 4
72057594037927972 -rw-r--r--    1 root     root             4 Dec 16 06:13 file.txt
new
cat: can't open 'link1.txt': Stale file handle
cat: can't open 'link1.txt': Stale file handle
rm: can't stat 'link1.txt': Stale file handle
```

而kata container rootfs，是由nydus 通过 virtiofs 传递 upper , lower, 并在guest中通过overlayfs merge。

# 缩小调查范围

> [!tip] 软件版本:
> * nydusd: v2.4.6(上游最新的正式`release`版本)
> * libfuse: 主线版本(commit : 12de0f60f9ab7eb2a9f8d84e1d1effcb52da954b)
> * kernel: `7.4.0-rc7` (目前发布的最新的release 版本, 截止 `2026-12-16`)

## 使用nydus 模拟复现

> [!warning] 排查是否是guest virtiofs导致。

`nydusd` 启动: 准备一个rootfs 目录(我这边直接解压的`initramfs`到当前目录mnt), 使用下面脚本启动
```sh
# 在fuse中构建一个lower
cp -ar mnt rootfs
mv rootfs mnt

# 创建upper相关目录
mkdifr -p mnt/fuse_fs/upper
mkdifr -p mnt/fuse_fs/lower
mkdifr -p mnt/fuse_fs/overlay

# 创建fuse 目录
mkdir -p fuse

# 执行nydusd，提供fuse service
# 这个是个前台进程
nydusd fuse \
    --shared-dir ./mnt \
    --writable \
    --mountpoint "fuse" \
    --apisock "$RUN_DIR/nydusd-api.sock" \
    --fuse-threads 1 \
    --log-level info \
    --log-file "tmp/test_nydusd.log"
    
# 我们再开一个窗口 
cd fuse
mount -t overlay overlay -o lowerdir=./rootfs,upperdir="fuse_fs/upper",workdir="fuse_fs/work",index=off fuse_fs/overlay

chroot fuse_fs/overlay

# 编写复现脚本执行
sh replay.sh
```

> [!note] 也会复现问题，错误和上面在`container`  中一致。

## 使用libfuse 模拟复现

> [!caution] 进一步排查是否是nydus问题

* 下载 `libfuse` 代码: [git链接](https://github.com/libfuse/libfuse.git)
* 修改`libfuse`代码
```diff
diff --git a/example/passthrough_ll.c b/example/passthrough_ll.c
index 0f3ed3fb..9c5b844b 100644
--- a/example/passthrough_ll.c
+++ b/example/passthrough_ll.c
@@ -540,13 +540,13 @@ static void lo_rename(fuse_req_t req, fuse_ino_t parent, const char *name,
 {
        int res;

-       if (flags) {
-               fuse_reply_err(req, EINVAL);
-               return;
-       }
+       //if (flags) {
+       //      fuse_reply_err(req, EINVAL);
+       //      return;
+       //}

-       res = renameat(lo_fd(req, parent), name,
-                       lo_fd(req, newparent), newname);
+       res = renameat2(lo_fd(req, parent), name,
+               lo_fd(req, newparent), newname, flags);

        fuse_reply_err(req, res == -1 ? errno : 0);
 }
```
* 编译 `libfuse`
```sh
mkdir build
cd build
meson prepare ..
ninja
```

* 执行下面步骤复现
```sh
# 使用 libfuse，提供fuse 服务
./libfuse/build/example/passthrough_ll -d -f -o source="mnt" -o xattr -o timeout=1 fuse

cd fuse

# 挂载overlayfs
mount -t overlay overlay -o lowerdir=./rootfs,upperdir="fuse_fs/upper",workdir="fuse_fs/work",index=off fuse_fs/overlay

chroot fuse/fuse_fs/overlay/
# 执行复现脚本
sh replay.sh
```

> [!note] 也会复现问题，错误和上面container中一致。

> [!success] 如果 [[#A.1 仅使用fuse 提供只读层|仅使用fuse 提供只读层]] 则不会复现问题。

# 附录
## A.1 仅使用fuse 提供只读层

* 参考 [[#使用libfuse 模拟复现]]  搭建只读层
* 在fuse目录之外创建可写层
```sh
mkdir -p host_fs/overlay
mkdir -p host_fs/upper
mkdir -p host_fs/lower
```
*  目录结构如下:
```sh
- fuse        # fuse mountpoint
- host_fs     # 可写层和rootfs
  - overlay   # overlay挂载点
  - upper     # 可写层
  - lower     # 可写层
- mnt         # fuse的passthrough 目录
```

* 执行mount命令挂载
```sh
mount -t overlay overlay -o lowerdir=./fuse,upperdir="host_fs/upper",workdir="host_fs/work",index=off host_fs/overlay
```

* chroot : `chroot host_fs/overlay/`
*  执行复现脚本: `sh replay.sh`
```
bash-5.2# sh replay.sh
total 8
17828769 -rw-r----- 2 root root 4 Dec 16 07:02 file.txt
17828769 -rw-r----- 2 root root 4 Dec 16 07:02 link1.txt
total 8
17828770 -rw-r----- 1 root root 4 Dec 16 07:02 file.txt
17828769 -rw-r----- 1 root root 4 Dec 16 07:02 link1.txt
new
old
old
```

> [!success] 执行成功 !