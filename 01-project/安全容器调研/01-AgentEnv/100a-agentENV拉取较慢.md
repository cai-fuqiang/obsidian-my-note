#  现象
执行 [[01e-agentENV数据重制]] 中的脚本, 清空本地缓存，测试懒加载:
```
[root@20261117-wfq-kata-3 ~]# sh restore.sh
rm -rf image-cache
rm -rf logs
rm -rf overlaybd
rm -rf persisted-sandboxes
rm -rf snapshot-local-cache
rm -rf snapshot-store
rm -rf template-builds
[root@20261117-wfq-kata-3 ~]# time aenv start tmp-snapshot
Started sandbox 01a1ea0a-0037-74b3-9655-45f5b54ec530
root@instance:/# exit
exit
Terminal session ended. Re-run `aenv cn 01a1ea0a-0037-74b3-9655-45f5b54ec530` to reconnect.
real	0m15.694s
user	0m0.052s
sys	0m0.005s
```

可以看到执行了很长时间。
此时我们如果查看 `ublk`拉取数据量:
```sh
[root@20261117-wfq-kata-3 ~]# curl -fsS http://127.0.0.1:9103/metrics |   awk '/^agentenv_overlaybd_remote_read_bytes_total\{/ {
    printf "%s bytes = %.2f MiB\n", $NF, $NF/1048576
  }'
66482867 bytes = 63.40 MiB
```
可以发现拉取了 `63M`, 这个数据和S3中所有的内存副本大小接近。
```
|sha256:f65117fb0b5bedba77acc12a316278fb2ca9a50ce8c4fd9e136274799702e06c|28.65MB|
|sha256:b293c2cb3bc200cf48aa0a68ce9268bea5c24a5e4d2db22ca43b137bdd5b38c3|27.73MB|
|sha256:33b134723cb3a2673622f139276cb73cdc63d479d261c39c1f8f9cf55adb725a|10.83MB|

# 和约为65M
```

> [!summary] 所以，看起来内存像是没有懒加载

# 获取ublk 访问量以及内存映射范围

我们重新制作快照，并通过 [[#A.3 容器使用的ublk设备获取]] 的方式，获取ublk的数据读取量:
```sh
[root@20261117-wfq-kata-3 ~]# for pid in $(pgrep firecracker); do   echo "=== Firecracker PID $pid ===";   ls -l /proc/$pid/fd 2>/dev/null | grep ublkb; done
=== Firecracker PID 1890811 ===
lr-x------ 1 root root 64 Nov 18 13:26 12 -> /dev/ublkb2
[root@20261117-wfq-kata-3 ~]# cat /sys/block/ublkb2/stat
   19460        0   155680    16531        0        0        0        0        0    12149    16531        0        0        0        0        0        0
[root@20261117-wfq-kata-3 ~]# curl -fsS http://127.0.0.1:9103/metrics |   awk '/^agentenv_overlaybd_remote_read_bytes_total\{/ {
    printf "%s bytes = %.2f MiB\n", $NF, $NF/1048576
  }'
71463603 bytes = 68.15 MiB
```

其中`stat`的各个列:

| 序号  | 字段名              | 单位  | 含义                           | 值           |
| --- | ---------------- | --- | ---------------------------- | ----------- |
| 3   | **read sectors** | 扇区  | 读取的**扇区总数**（每扇区固定 **512字节**） | 155680(76M) |
| 4   | **read ticks**   | 毫秒  | 所有读请求的**累计等待时间**             | 16531(16s)  |
所以, 得出的结果符合测试现象。

另外查看进程 ublk smap
```sh
[root@20261117-wfq-kata-3 ~]# cat /proc/1890811/smaps |grep ublk -A 5 |grep Pss |awk '{sum +=$2} END {print sum/1024}'
78.0469
```
也差不多符合预期。大概是hypervisor层真的请求了 `78 M` 的内存数据。

另外，ublk的映射很奇怪:
```
7fdd7d9fd000-7fdd7fbbd000 rw-p 00000000 00:09 1689                       /dev/ublkb2
7fdd7fbbd000-7fdd7fbfd000 rw-p 00000000 00:00 0
7fdd7fbfd000-7fdd7fd3d000 rw-p 02200000 00:09 1689                       /dev/ublkb2
7fdd7fd3d000-7fdd7fd7d000 rw-p 00000000 00:00 0
7fdd7fd7d000-7fdd7fdfd000 rw-p 02380000 00:09 1689                       /dev/ublkb2
7fdd7fdfd000-7fdd7fe3d000 rw-p 00000000 00:00 0
```

其像是在`ublk2`映射下，抠出一些`hole`, 这些后，由Hypervisor进行解映射。让AI分析了下，认为是Guest 报告的free page range，在host侧解映射（virtio-ballon)

```
7f0cc79d3000-7f0ccfb13000 rw-p 00000000 00:09 1698                       /dev/ublkb4
Size:             132352 kB
Rss:               24532 kB
Pss:               24532 kB
Pss_Dirty:         18336 kB
--
7f0ccfb13000-7f0ccfb53000 rw-p 00000000 00:00 0
Size:                256 kB
Rss:                   0 kB
Pss:                   0 kB
--
7f0ccfb53000-7f0ccfbd3000 rw-p 08180000 00:09 1698                       /dev/ublkb4
Size:                512 kB
Rss:                   0 kB
Pss:                   0 kB
--
7f0ccfbd3000-7f0ccfdd3000 rw-p 00000000 00:00 0
Size:               2048 kB
Rss:                   0 kB
Pss:                   0 kB
--
7f0ccfdd3000-7f0cd9b93000 rw-p 08400000 00:09 1698                       /dev/ublkb4
Size:             161536 kB
Rss:               10804 kB
Pss:               10804 kB
Pss_Dirty:         10664 kB
```

我们记录Pss Dirty:
```
[root@20261117-wfq-kata-3 ~]# cat /proc/1890984/smaps |grep -E 'rw|r-' -A 6 |grep "Pss:" |awk '{sum+=$2} END {print sum}'
67007
[root@20261117-wfq-kata-3 ~]# cat /proc/1890984/smaps |grep -E 'rw|r-' -A 6 |grep Pss_Dirty |awk '{sum+=$2} END {print sum}'
44350
```

> [!summary] 疑似是guest 访问内存导致, 在Guest启动后，写内存很多。。。40M 左右。

## 通过bpftrace进一步测试
### 测试容器命令发起和VCPU_RUN时间差
执行步骤是:
1. 执行[[agent-env-restore.sh]]
2. 执行 [[trace_vcpu_run.bpftrace]] bpftrace脚本
3. 启动容器
```
Start tracing AENV memory cache and KVM_RUN
[4000 ms] CACHE:  1.7M	/var/lib/aenv/image-cache/memory-blocks/


[4375 ms] KVM_RUN: pid=1895296 tid=1895625 comm=fc_vcpu 0


[4375 ms] KVM_RUN: pid=1895296 tid=1895626 comm=fc_vcpu 1
[4500 ms] CACHE:  4.3M	/var/lib/aenv/image-cache/memory-blocks/
[5000 ms] CACHE:  6.3M	/var/lib/aenv/image-cache/memory-blocks/
[5500 ms] CACHE:  9.0M	/var/lib/aenv/image-cache/memory-blocks/
[6000 ms] CACHE:  13M	/var/lib/aenv/image-cache/memory-blocks/
...
[16500 ms] CACHE:  61M	/var/lib/aenv/image-cache/memory-blocks/
[17000 ms] CACHE:  61M	/var/lib/aenv/image-cache/memory-blocks/
[17500 ms] CACHE:  61M	/var/lib/aenv/image-cache/memory-blocks/
```

目前`trace_vcpu_run.bpftrace` 监控`memory-blocks` DIR是 `500ms`一次，所以说，而`memory-blocks` 目录的创建是在`systemctl restart aenv`结束后，所以说，启动容器命令发起，到容器走到 `KVM_RUN`, 时间不到`400ms`, 而之后，虚拟机已经启动，估计在等某些服务启动，这些服务会访问大量内存。导致内存从远端拉取耗时。

### 测试faultin
测试脚本: [[kvm_hva_to_hpa.bpf]]
结果如下:

```
========== [30005 ms] ==========
@fault: 1614
@size_kb: 6456
@read_kb: 4452
@write_kb: 2004
@us: 437794
-------- TOTAL --------
@fault_all: 11943
@size_all_kb: 47772
@read_all_kb: 35420
@write_all_kb: 12352
@time_all: 12240216

========== [31005 ms] ==========
@fault: 484
@size_kb: 1936
@read_kb: 1304
@write_kb: 632
@us: 357208
-------- TOTAL --------
@fault_all: 12427
@size_all_kb: 49708
@read_all_kb: 36724
@write_all_kb: 12984
@time_all: 12597424
```

整个容器启动大概是`10s+`,  而`faultin` 的总时间也在`12s+`，另外，`faultin` 的数据量已经在`48M` 左右，说明大部分是`faultin` 触发。

# 附录
## A.1 获取ublk拉取量

`ublk daemon` metrics listen 地址:
```toml
[ublk]
daemon_metrics_listen_addr = "0.0.0.0:9103"
```

通过下面命令可以获取本次启动拉取量:
```sh
curl -fsS http://127.0.0.1:9103/metrics |   awk '/^agentenv_overlaybd_remote_read_bytes_total\{/ {
    printf "%s bytes = %.2f MiB\n", $NF, $NF/1048576
  }'
```
输出:
```
36466765 bytes = 34.78 MiB
```
## A.2 ublk 预读窗口调整

读取预读窗口值:
```sh
for f in /sys/block/ublkb*/queue/read_ahead_kb; 
do
	printf '%s: %s KiB\n' "$f" "$(cat "$f")" 
done
```

关闭预读窗口:
```sh
for f in /sys/block/ublkb*/queue/read_ahead_kb; 
do 
	echo 0 > "$f" 
done
```

## A.3 容器使用的ublk设备获取

通过下面命令可以看到`running`的`firecracker`进程打开的文件描述符:
```sh
for pid in $(pgrep firecracker); do   echo "=== Firecracker PID $pid ===";   ls -l /proc/$pid/fd 2>/dev/null | grep ublkb; done
```

输出:
```
=== Firecracker PID 1879945 ===
lr-x------ 1 root root 64 Nov 18 11:47 12 -> /dev/ublkb4
lrwx------ 1 root root 64 Nov 18 11:47 41 -> /dev/ublkb3
lr-x------ 1 root root 64 Nov 18 11:47 55 -> /dev/ublkb0
```
通过下面命令, 可以获取block设备的一些信息:
```sh
[root@20261117-wfq-kata-3 ~]# lsblk -o NAME,MAJ:MIN,RM,SIZE,RO,TYPE,MOUNTPOINT |grep -E 'NAME|ublk'
NAME   MAJ:MIN RM   SIZE RO TYPE MOUNTPOINT
ublkb0 259:0    0    64G  0 disk
ublkb1 259:1    0    64G  0 disk
ublkb2 259:2    0     1G  0 disk
ublkb3 259:3    0    64G  0 disk
ublkb4 259:4    0     1G  0 disk
ublkb5 259:5    0    64G  0 disk
ublkb6 259:6    0     1G  0 disk
```

可得到下面关系:

| ublk设备 | RW  | 大小  | 用途                  |
| ------ | --- | --- | ------------------- |
| ublk0  | RO  | 64G | 用作`/agentenv` 只读挂载层 |
| ublk3  | RW  | 64G | 用作根文件系统的backend     |
| ublk4  | RO  | 1G  | 用作内存backend         |
