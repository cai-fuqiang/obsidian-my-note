---
share_link: https://39.107.100.184:3001/xc2p5ihn#O+cE55k7fp8NcbdkQ2Xx+Q
share_updated: 2026-12-02T13:12:12+08:00
---
# 附录
# A.1 guest 网络
### Guest网口 
```
[root@A06-R08-I134-73-919XB72 pvm]# crictl exec 853003f170098 ifconfig
eth0      Link encap:Ethernet  HWaddr 4A:7D:B9:8A:60:E9
          inet addr:10.4.0.7  Bcast:10.4.0.255  Mask:255.255.255.0
          inet6 addr: fe80::487d:b9ff:fe8a:60e9/64 Scope:Link
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:22 errors:0 dropped:0 overruns:0 frame:0
          TX packets:7 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:1872 (1.8 KiB)  TX bytes:586 (586.0 B)
          
lo        Link encap:Local Loopback
          inet addr:127.0.0.1  Mask:255.0.0.0
          inet6 addr: ::1/128 Scope:Host
          UP LOOPBACK RUNNING  MTU:65536  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
```

### Guest 路由
```
[root@A06-R08-I134-73-919XB72 pvm]# crictl exec 853003f170098 iproute
default via 10.4.0.1 dev eth0
10.4.0.0/24 dev eth0 scope link  src 10.4.0.7
```

## host default Namespace
### Host Default Namespace 网口

```
7: nerdctl0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether ca:70:21:7c:87:91 brd ff:ff:ff:ff:ff:ff
    inet 10.4.0.1/24 brd 10.4.0.255 scope global nerdctl0
       valid_lft forever preferred_lft forever
    inet6 fe80::c870:21ff:fe7c:8791/64 scope link proto kernel_ll
       valid_lft forever preferred_lft forever
10: veth1b2eb90f@if2: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master nerdctl0 state UP group default
    link/ether 46:87:eb:d2:1b:a6 brd ff:ff:ff:ff:ff:ff link-netns cni-1e61e98d-ed81-210b-e606-477f1428a6ac
    inet6 fe80::4487:ebff:fed2:1ba6/64 scope link proto kernel_ll
       valid_lft forever preferred_lft forever
```

### Host Default Namespace 路由
```
[root@A06-R08-I134-73-919XB72 pvm]# ip route
default via 10.226.134.65 dev eth0 proto static metric 100
10.4.0.0/24 dev nerdctl0 proto kernel scope link src 10.4.0.1
10.226.134.64/27 dev eth0 proto kernel scope link src 10.226.134.73 metric 100
```

### Host Default Namespace Nat
```
Chain POSTROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 CNI-bee7f2e80ffcec26cf3aa924  0    --  *      *       10.4.0.7             0.0.0.0/0            /* name: "bridge" id: "65f1ee3c692915a16a4e84067aa609ea7b24ae366df3b767f37524bd53cbca4d" */

Chain CNI-bee7f2e80ffcec26cf3aa924 (1 references)
 pkts bytes target     prot opt in     out     source               destination
    # 源IP 为 10.4.0.0/24 不进行snat
    0     0 ACCEPT     0    --  *      *       0.0.0.0/0            10.4.0.0/24          /* name: "bridge" id: "65f1ee3c692915a16a4e84067aa609ea7b24ae366df3b767f37524bd53cbca4d" */
    0     0 MASQUERADE  0    --  *      *       0.0.0.0/0           !224.0.0.0/4          /* name: "bridge" id: "65f1ee3c692915a16a4e84067aa609ea7b24ae366df3b767f37524bd53cbca4d" */
```

### Host Default Namespace Nat

```
[root@A06-R08-I134-73-919XB72 ublksrv]# tc qdisc show dev nerdctl0 ingress
[root@A06-R08-I134-73-919XB72 ublksrv]# tc qdisc show dev veth1b2eb90f ingress
[root@A06-R08-I134-73-919XB72 ublksrv]# tc qdisc show dev nerdctl0
qdisc noqueue 0: root refcnt 2
[root@A06-R08-I134-73-919XB72 ublksrv]# tc qdisc show dev veth1b2eb90f
qdisc noqueue 0: root refcnt 2
```

## Host Default Namespace bridge
```
[root@A06-R08-I134-73-919XB72 ublksrv]# brctl show
bridge name     bridge id               STP enabled     interfaces
nerdctl0                8000.ca70217c8791       no              veth1b2eb90f
```
## Host VMM Namespace

### Host VMM Namespace网口

```
[root@A06-R08-I134-73-919XB72 ublksrv]# ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo
       valid_lft forever preferred_lft forever
2: eth0@if10: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether 4a:7d:b9:8a:60:e9 brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet 10.4.0.7/24 brd 10.4.0.255 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::487d:b9ff:fe8a:60e9/64 scope link proto kernel_ll
       valid_lft forever preferred_lft forever
3: tap0_kata: <BROADCAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP group default qlen 1000
    link/ether 16:7b:6e:0b:67:69 brd ff:ff:ff:ff:ff:ff
    inet6 fe80::147b:6eff:fe0b:6769/64 scope link proto kernel_ll
       valid_lft forever preferred_lft forever
```

### Host VMM Namespace 路由
```
[root@A06-R08-I134-73-919XB72 ublksrv]# ip route
default via 10.4.0.1 dev eth0
10.4.0.0/24 dev eth0 proto kernel scope link src 10.4.0.7
```

### Host VMM Namespace Nat
```
[root@A06-R08-I134-73-919XB72 ublksrv]# iptables -nvL -t nat
Chain PREROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination

Chain INPUT (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination

Chain OUTPUT (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination

Chain POSTROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
```

### Host VMM Namespace TC
qdisc
```
[root@A06-R08-I134-73-919XB72 ublksrv]# tc q |grep -E 'tap0|eth0'
qdisc noqueue 0: dev eth0 root refcnt 2
qdisc ingress ffff: dev eth0 parent ffff:fff1 ----------------
qdisc fq_codel 0: dev tap0_kata root refcnt 2 limit 10240p flows 1024 quantum 1514 target 5ms interval 100ms memory_limit 32Mb ecn drop_batch 64
qdisc ingress ffff: dev tap0_kata parent ffff:fff1 ----------------
```

filter:
```
[root@A06-R08-I134-73-919XB72 ublksrv]# tc filter show dev eth0 ingress
filter parent ffff: protocol all pref 49152 u32 chain 0
filter parent ffff: protocol all pref 49152 u32 chain 0 fh 800: ht divisor 1
filter parent ffff: protocol all pref 49152 u32 chain 0 fh 800::800 order 2048 key ht 800 bkt 0 terminal flowid not_in_hw
  match 00000000/00000000 at 0
	action order 1: mirred (Egress Redirect to device tap0_kata) stolen
	index 2 ref 1 bind 1

[root@A06-R08-I134-73-919XB72 ublksrv]# tc filter show dev tap0_kata ingress
filter parent ffff: protocol all pref 49152 u32 chain 0
filter parent ffff: protocol all pref 49152 u32 chain 0 fh 800: ht divisor 1
filter parent ffff: protocol all pref 49152 u32 chain 0 fh 800::800 order 2048 key ht 800 bkt 0 terminal flowid not_in_hw
  match 00000000/00000000 at 0
	action order 1: mirred (Egress Redirect to device eth0) stolen
	index 1 ref 1 bind 1
```

以dev eth0 的 ingress为例, 介绍每一条规则:
```
filter parent ffff: protocol all pref 49152 u32 chain 0
```

| 字段                 | 含义                                                                                           |
| ------------------ | -------------------------------------------------------------------------------------------- |
| **`filter`**       | 表明这是一条过滤器（filter）条目。                                                                         |
| **`parent ffff:`** | 过滤器挂载的**父句柄**。`ffff:` 是 **ingress qdisc 的固定句柄**，表示这条filter 挂在 `eth0` 的 **==入向==**处理路径上。      |
| **`protocol all`** | 匹配**所有以太网协议类型**（IPv4、IPv6、ARP、VLAN 等），不限于某一种。                                                |
| **`pref 49152`**   | **优先级（preference）** 为 49152。数值越小优先级越高，同优先级下按顺序执行。49152 是一个较大的值，说明这条规则优先级较低，但当前链上只有它，所以实际无竞争。 |
| **`u32`**          | 过滤器类型为 **`u32` 分类器**，这是 Linux TC 中最灵活、最常用的分类器之一，支持按任意偏移量匹配数据包内容。                             |
| **`chain 0`**      | 位于**链 0**，即标准的 ingress 处理链。                                                                  |

```
filter parent ffff: protocol all pref 49152 u32 chain 0 fh 800: ht divisor 1
```

| 字段                 | 含义                                                                                                            |
| ------------------ | ------------------------------------------------------------------------------------------------------------- |
| **`fh 800:`**      | **过滤器句柄（filter handle）** 为 `800:`。这是 TC 内部给这条 u32 过滤器分配的标识，用于后续引用和定位。                                         |
| **`ht divisor 1`** | u32 分类器内部使用**哈希表（hash table）** 来组织匹配规则。`divisor 1` 表示哈希表的**除数为 1**，即只有 **1 个桶（bucket）**。因为这里只有一条规则，不需要多个桶来分散。 |
```
filter parent ffff: protocol all pref 49152 u32 chain 0 fh 800::800 order 2048 key ht 800 bkt 0 terminal flowid not_in_hw
```

| 字段                     | 含义                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------- |
| **`fh 800::800`**      | 过滤器的**完整句柄**。`800:` 是过滤器句柄，`::800` 是该表内的具体条目句柄。合起来唯一标识这条规则。                           |
| **`order 2048`**       | 该规则在哈希桶内的**排列顺序**为 2048。u32 分类器按 order 值顺序检查同一桶内的规则。<br>2048                          |
| **`key ht 800 bkt 0`** | 该规则的 **key** 位于哈希表 `800` 的**桶 0（bucket 0）** 中。由于 `divisor 1`，所有规则都在桶 0。               |
| **`terminal`**         | 一旦这条规则匹配成功，就**终止**对该链后续规则的检查，不再继续往下匹配。                                                |
| **`flowid not_in_hw`** | 规则指向的**流 ID（flowid）** 未设置（`not_in_hw` 表示未硬件卸载，也没有绑定到具体的 class）。因为这里只做重定向动作，不需要分类到某个流。 |
| **`rule hit 32`**      | 该规则**被命中（检查）了 32 次**。                                                                 |
| **`success 32`**       | 其中**匹配成功 32 次**。命中 32 次、成功 32 次，说明所有经过这条规则检查的包都匹配上了（因为是全量匹配）。                         |
```
action order 1: mirred (Egress Redirect to device tap0_kata) stolen
```
| 字段                                          | 含义                                                                                                          |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| **`action order 1`**                        | 这是该过滤器的**第 1 个动作**（order 1）。一个过滤器可以挂多个动作，按 order 顺序执行。                                                      |
| **`mirred`**                                | 动作类型为 **mirred**（mirror + redirect），即**镜像/重定向**动作。                                                          |
| **`(Egress Redirect to device tap0_kata)`** | 具体行为：将数据包**重定向到 `tap0_kata` 设备的出向（Egress）**。数据包会从 `tap0_kata` 的发送方向注入，相当于“从 `tap0_kata` 发出去”，从而进入 Kata 虚拟机。 |
| **`stolen`**                                | 数据包被**“窃取”**。表示重定向后，该包**不再继续走 `eth0` 的后续正常处理路径**（不会被宿主机协议栈的 `eth0` 入向再处理一遍）。                                |
附:

哈希表(ht)--桶(bkt)--规则--order 之间的关系
```
哈希表 (ht 800)
├── 桶 0 (bkt 0)  ←── 由 key % divisor 决定
│   ├── order 2048  ── 规则 A
│   ├── order 4096  ── 规则 B
│   └── order 6144  ── 规则 C
├── 桶 1 (bkt 1)
│   └── ...
└── 桶 N ...
```