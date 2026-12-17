---
share_link: https://39.107.100.184:3001/ltui2o90#I7INFvOdD6XO12dFWVMKFw
share_updated: 2026-12-02T15:13:33+08:00
---
# 拓扑示意

![[安全容器网络调研-my_network_test.svg|600]]

该拓扑同图 [[00-kata网络调研#CNI 改造]],  仅仅是变动了下各个层的ip 网段。
# 具体步骤
## 网络初始化
* 网络初始化脚本: [[kata-setup-network.sh]]
* 网络还原脚本

> [!danger] 建议在可以做破坏性试验的物理机/虚拟机上测试。

## 启动虚拟机

目前有两个`netns`:
```
[root@A06-R08-I134-73-919XB72 openEuler-2403]# ip netns list
vm-b (id: 1)
vm-a (id: 0)
```

需要在这两个`netns`上分别创建一个虚拟机

启动虚拟机脚本在 : [[kata-ns-start-qemu.sh|test_mynetwork.sh]]

> [!note] 由于需要创建两个虚拟机，所以这两个虚拟机不能共用一个脚本。主要的改动是镜像。
> ```diff
>[root@A06-R08-I134-73-919XB72 openEuler-2403]# diff -Naru test_mynetwork.sh  test_mynetwork2.sh
> --- test_mynetwork.sh	2026-12-02 10:06:41.279950948 +0800
> +++ test_mynetwork2.sh	2026-12-02 10:14:59.440488163 +0800
> @@ -11,7 +11,7 @@
>  ## /usr/bin/qemu-system-x86_64
> 
>  ## qemu-system-x86_64 -name guest=centos8 \
> -IMG=openEuler-24.03-LTS-x86_64.qcow2
> +IMG=openEuler-24.03-LTS-x86_64_2.qcow2
>  ## IMG=ubuntu-24.04-pvm-kata.img
>  /export/wfq/qemu-wang-upstream/build/qemu-system-x86_64  \
>          -name guest=centos8 \
> ```
> 镜像可以用下面方法copy
> ```sh
> cp --reflink=always  $SRC $DST
> ```

在两个网络命名空间中启动虚拟机:

启动第一个虚拟机:
```sh
ip netns exec vm-a sh test_mynetwork.sh
```
启动第二个虚拟机:
```sh
ip netns exec vm-b sh test_mynetwork2.sh
```

如果需要链接虚拟机串口，需要进入到命名空间里面链接，例如链接`vm-a`:
```
ip netns exec vm-a telnet localhost 66669
```

虚拟机中，可以用下面命令配置网络:
```
nmcli connection add \
    type ethernet \
    con-name ens3 \
    ifname ens3 \
    ipv4.method manual \
    ipv4.addresses 192.168.250.21/30 \
    ipv4.gateway 192.168.250.22 \
    ipv4.dns "223.5.5.5 114.114.114.114" \
    ipv6.method disabled \
    connection.autoconnect yes
```

> [!success] 此时，两个虚拟机无论是硬件的配置(macaddr)，还是软件测配置(ip address, ip route) 均相同，符合虚拟机级别快照的要求。


## 验证网络

### 验证和外网通信
在虚拟机中ping 外部网络:
```
[root@localhost /]# ping mirrors.jd.com
PING mirrors.jd.com (10.226.3.5) 56(84) bytes of data.
64 bytes from mirrors.jd.com (10.226.3.5): icmp_seq=1 ttl=55 time=0.178 ms
64 bytes from mirrors.jd.com (10.226.3.5): icmp_seq=2 ttl=55 time=0.280 ms
```

可以通信

### 验证和内部网络通信

> [!note] 因为两个虚拟机是使用一套硬件配置，镜像也都是一样。我们简单修改下hostname 来辅助识别两个虚拟机
> * `hostnamectl set-hostname vm-a  # For vm-a`
> * `hostnamectl set-hostname vm-b  # For vm-b`

**_ping br-vm bridge_**

 ```
 [root@localhost /]# ping 10.203.0.1
 PING 10.203.0.1 (10.203.0.1) 56(84) bytes of data.
 64 bytes from 10.203.0.1: icmp_seq=1 ttl=63 time=0.163 ms
 ```

**_host connect vm_**
```
[root@A06-R08-I134-73-919XB72 ublksrv]# ssh root@10.203.0.7 "hostname" 2>/dev/null
root@10.203.0.7's password:
vm-a
[root@A06-R08-I134-73-919XB72 ublksrv]# ssh root@10.203.0.8 "hostname" 2>/dev/null
root@10.203.0.8's password:
vm-b
```

**_vm connect each other_**
```
[root@vm-a ~]# ssh 10.203.0.8 hostname 2> /dev/null
root@10.203.0.8's password:
vm-b
```

# 总结

> [!summary] 下面测试均达到预期
> * 虚拟机视角看，使用同一IP
> * `k8s` 可以使用`CNI`的`IP` 管理虚拟机
> * 虚拟机之间可以用CNI的IP相互通信（这个需求和快照方案不匹配，但是为了兼容性，支持下)