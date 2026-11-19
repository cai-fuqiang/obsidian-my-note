
# 环境初始化
1. prepare aenv
```
chown -R root:root /var/lib/aenv/
/usr/local/bin/server --setup-only
/usr/local/bin/server --setup-host
ip tuntap add tap0 mode tap user 0
# 修改 /etc/systemd/system/aenv.service 将 User 和 Group 修改为 root
```
修改

2.  start aenv: `systemctl restart aenv`

# 功能验证

## 下载镜像:
```
aenv pull ubuntu:22.04 --name ubuntu
```

执行完后打印:
```
oss file uploaded key=snapshots/managed-layers/sha256:6e9ecf536cca4ce646b54b44b0739684b497ed55a031a0be8cb17b7884d54d92 artifact="rootfs_layer" size_bytes=48643394 elapsed_ms=1111
oss file uploaded key=snapshots/managed-layers/sha256:0d812acc62c49b84eed50f50609e76481970de8a5dfd4af32f31674a58c155d8 artifact="rootfs_layer" size_bytes=1809 elapsed_ms=48
oss file uploaded key=snapshots/managed-layers/sha256:f65117fb0b5bedba77acc12a316278fb2ca9a50ce8c4fd9e136274799702e06c artifact="memory_layer" size_bytes=30045150 elapsed_ms=845
```
可见生成了两个镜像层，和一个内存层:
* block layer0: `6e9ecf536cca4ce646b54b44b0739684b497ed55a031a0be8cb17b7884d54d92`
* block layer1: `0d812acc62c49b84eed50f50609e76481970de8a5dfd4af32f31674a58c155d8`
* memory layer0: `f65117fb0b5bedba77acc12a316278fb2ca9a50ce8c4fd9e136274799702e06c`
在s3上也能看到相应文件:
![[s3对象存储展示.png]]

`aenv template list`输出:
```
│ name   │ TEMPLATE ID                          │ STATUS │ CPU │ MEM (MiB) │ DISK (MiB) │ UPDATED                  │
├────────┼──────────────────────────────────────┼────────┼─────┼───────────┼────────────┼──────────────────────────┤
│ ubuntu │ 01a1e98a-da41-71e1-aa31-2a7976e5a7e7 │ ready  │ 2   │ 1024      │ 65536      │ 2026-11-17T12:46:50.173Z │
```

> [!note] 从上面现象可知，`agentENV`拉镜像过程，会创建一个template。

查看元数据:
```
[root@20261117-wfq-kata-3 ~]# cat /var/lib/aenv/snapshot-local-cache/runtime/01a1e98a-da41-71e1-aa31-2a7976e5a7e7/memory/image.json |jq .lowers[].dir
"/var/lib/aenv/image-cache/commits/sha256-f65117fb0b5bedba77acc12a316278fb2ca9a50ce8c4fd9e136274799702e06c"
[root@20261117-wfq-kata-3 ~]# cat /var/lib/aenv/snapshot-local-cache/runtime/01a1e98a-da41-71e1-aa31-2a7976e5a7e7/rootfs/image.json |jq .lowers[].dir
"/var/lib/aenv/image-cache/commits/sha256-6e9ecf536cca4ce646b54b44b0739684b497ed55a031a0be8cb17b7884d54d92"
"/var/lib/aenv/image-cache/commits/sha256-0d812acc62c49b84eed50f50609e76481970de8a5dfd4af32f31674a58c155d8"
```
## 使用template 创建容器，并打快照
执行下面命令`aenv start 01a1e98a-da41-71e1-aa31-2a7976e5a7e7`

如果此时，我们再打快照:
```
[root@20261117-wfq-kata-3 ~]# aenv list --output json | jq -r .[].sandboxID
01a1e99b-6cb5-7680-b43e-a87ee5e3ecf4
[root@20261117-wfq-kata-3 ~]# aenv snapshot create 01a1e99b-6cb5-7680-b43e-a87ee5e3ecf4 --name tmp-snapshot
[root@20261117-wfq-kata-3 ~]# aenv snapshot list  --output json |jq -r .[].snapshotID
01a1e9a2-90f6-7f41-83ee-595e32bf94a0
```


我们查看元数据:
```sh
[root@20261117-wfq-kata-3 ~]# cat /var/lib/aenv/snapshot-local-cache/runtime/01a1e9a2-90f6-7f41-83ee-595e32bf94a0/rootfs/image.json  |jq -r .lowers[].dir |sed 's/\// /g' |awk '{print $6}'
sha256-6e9ecf536cca4ce646b54b44b0739684b497ed55a031a0be8cb17b7884d54d92
sha256-0d812acc62c49b84eed50f50609e76481970de8a5dfd4af32f31674a58c155d8
sha256-3f3b066a6ec29a3822856c9377ec3b0c3d1e1c16b135202e760b9d312b09dae5
sha256-3f00fde632d19adb82cec49541a68285c283dff3c5e526c636b3a264bc524197
[root@20261117-wfq-kata-3 ~]# cat /var/lib/aenv/snapshot-local-cache/runtime/01a1e9a2-90f6-7f41-83ee-595e32bf94a0/memory/image.json  |jq -r .lowers[].dir |sed 's/\// /g' |awk '{print $6}'
sha256-f65117fb0b5bedba77acc12a316278fb2ca9a50ce8c4fd9e136274799702e06c
sha256-b293c2cb3bc200cf48aa0a68ce9268bea5c24a5e4d2db22ca43b137bdd5b38c3
sha256-33b134723cb3a2673622f139276cb73cdc63d479d261c39c1f8f9cf55adb725a
```

无论是内存还是存储，都增加了两层。

## 测试s3 懒加载

> [!todo] 后续的调研细节见: [[100a-agentENV拉取较慢]]

目前发现，磁盘懒加载现象明显。内存懒加载尤其是低负载，在容器从快照拉取后，会访问很多的内存，现象不明显。

# 附录

# A.1 启动server报错解决方案

**_case 1_**
```
[root@20261117-wfq-kata-3 ~]# /usr/local/bin/server
Error: load managed API key

Caused by:
    0: validate managed secret directory /var/lib/aenv/secrets
    1: must be owned by uid 0, found uid 993

```

 解决方案:
 ```
 chown root:root /var/lib/aenv/secrets/
 chown root:root /var/lib/aenv/secrets/api-key
 ```

**_case 2:_**

```
[root@20261117-wfq-kata-3 ~]# /usr/local/bin/server
2026-11-17T06:54:16.697171Z  INFO agentenv::setup: running environment setup
Error: missing AENV runtime requirements: command umoci (provided by umoci); run `server --setup-only` or install the listed packages manually
[root@20261117-wfq-kata-3 ~]# /usr/local/bin/server --setup-only
2026-11-17T06:54:34.036737Z  INFO agentenv::setup::packages: installing missing runtime packages packages=["umoci"]
```
解决方案:
```
/usr/local/bin/server --setup-only
```

**_case3:_**
```
[root@20261117-wfq-kata-3 ~]# systemctl status aenv
● aenv.service - AgentENV Server
     Loaded: loaded (/etc/systemd/system/aenv.service; enabled; preset: disabled)
     Active: activating (auto-restart) (Result: exit-code) since Tue 2026-11-17 14:54:51 CST; 4s ago
    Process: 15568 ExecStart=/usr/local/bin/server (code=exited, status=1/FAILURE)
   Main PID: 15568 (code=exited, status=1/FAILURE)
[root@20261117-wfq-kata-3 ~]# /usr/local/bin/server
2026-11-17T06:56:04.977984Z  WARN agentenv::setup: runtime user added to the kvm group; restart its session before starting AENV manually user="aenv"
2026-11-17T06:56:04.978059Z  INFO uvm_ublk::ctrl: ublk kernel module not loaded; attempting automatic load
modprobe: FATAL: Module ublk_drv not found in directory /lib/modules/6.6.0-72.0.0.76.oe2403sp1.x86_64
modprobe: FATAL: Module ublk_drv not found in directory /lib/modules/6.6.0-72.0.0.76.oe2403sp1.x86_64
```

解决方案: 使用==高版本内核==, 以支持ublk
* 下载kernel包: 我直接使用最新版本: `7.3.4`, 并打开编译选项`CONFIG_BLK_DEV_UBLK=m`
*  安装下面依赖包: `gcc`, `flex` 等等
* 在内核目录中执行, `make bzImage -j 128 && make modules -j 128 && make modules_install && make install && reboot`

**_case4: 镜像源网速过慢_**

可以替换下面镜像源
```
docker.m.daocloud.io
```

