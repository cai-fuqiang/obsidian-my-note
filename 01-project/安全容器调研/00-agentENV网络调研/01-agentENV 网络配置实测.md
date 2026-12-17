---
share_link: https://39.107.100.184:3001/4uxzkx2n#9mYwQ3rFrbLrNHZNv3Beug
share_updated: 2026-12-02T13:12:39+08:00
---

# 实测总结

颜色说明:
* ==VM相同配置(send 路径路由)==
* ==🔴VM不同配置==
* ==🟢recv 路径路由==
## VM 配置

| 配置项        | VM0                                                                                            | VM1 |
| ---------- | ---------------------------------------------------------------------------------------------- | --- |
| vm.eth0.ip | ==169.254.0.21/30==                                                                            | <   |
| vm.route   | ==default via 169.254.0.22 dev eth0<br>169.254.0.20/30 dev eth0 scope link  src 169.254.0.21== | <   |

## Host VM namespace 配置

| 配置项       | VM0 namespace                                                               | VM1 namespace                                                              | Host default namespace |
| --------- | --------------------------------------------------------------------------- | -------------------------------------------------------------------------- | ---------------------- |
| tap0.ip   | ==169.254.0.22/30==                                                         | <                                                                          | NOT RUNNING            |
| vpeer inf | vpeer@if==🔴1661==                                                          | vpeer@if==🔴1657==                                                         | NOT FOUND              |
| vpeer.ip  | 10.12.0.==🔴13==/31                                                         | 10.12.0.==🔴5==/31                                                         | -                      |
| ip route  | ==default via 10.12.0.== ==🔴12== ==/31==<br>==🟢169.254.0.20/30 dev tap0== | ==default via 10.12.0.== ==🔴4== ==/31==<br>==🟢169.254.0.20/30 dev tap0== | 不在这里总结                 |
| nat       | snat<br>==169.254.0.21  -> 10.11.0.== ==🔴6==                               | snat<br>==169.254.0.21  -> 10.11.0.== ==🔴2==                              |                        |
## Host Default Namespace配置

VM vpeer pair:

| 配置项            | inf name    | ip                  |
| -------------- | ----------- | ------------------- |
| VM0.vpeep.veth | veth==🔴6== | 10.12.0.==🔴12==/31 |
| VM1.vpeep.veth | veth==🔴2== | 10.12.0.==🔴4==/31  |
route:

| 配置项    | value                                                                      |
| ------ | -------------------------------------------------------------------------- |
| VM0 相关 | ==🟢10.11.0.== ==🔴6== ==🟢via 10.12.0.== ==🔴13== ==🟢dev veth-== ==🔴6== |
| VM1 相关 | ==🟢10.11.0.== ==🔴2== ==🟢via 10.12.0.== ==🔴5== ==🟢dev veth-== ==🔴2==  |
netfilter
```
POSTROUTING MASQUERADE  10.11.0.0/16 -> 0.0.0.0/0
```
# 附录
## A.1 实操过程
### Guest ip/route 查看
```
/ # ip addr show eth0
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast qlen 1000
    link/ether 96:8a:dd:9e:7e:66 brd ff:ff:ff:ff:ff:ff
    inet 169.254.0.21/30 brd 169.254.0.23 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::948a:ddff:fe9e:7e66/64 scope link
       valid_lft forever preferred_lft forever
/ # ip route
default via 169.254.0.22 dev eth0
169.254.0.20/30 dev eth0 scope link  src 169.254.0.21
```

### Host VM namespace
**VM0**
```
nsenter -n -t 1250685

[root@20261117-wfq-kata-3 ~]# ip addr show tap0 |grep 'inet ' |awk '{print $2}'
169.254.0.22/30
[root@20261117-wfq-kata-3 ~]# ip addr show vpeer |grep 'inet ' |awk '{print $2}'
10.12.0.13/31

[root@20261117-wfq-kata-3 ~]# ip route
default via 10.12.0.12 dev vpeer proto static
10.12.0.12/31 dev vpeer proto kernel scope link src 10.12.0.13
169.254.0.20/30 dev tap0 proto kernel scope link src 169.254.0.22

[root@20261117-wfq-kata-3 ~]# iptables -nvL -t nat
[root@20261117-wfq-kata-3 ~]# iptables -nvL -t nat
Chain PREROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 AGENTENV-EGRESS-PROXY  0    --  tap0   *       0.0.0.0/0            0.0.0.0/0
  131  7860 DNAT       0    --  vpeer  *       0.0.0.0/0            10.11.0.6            to:169.254.0.21

Chain POSTROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    0     0 SNAT       0    --  *      vpeer   169.254.0.21         0.0.0.0/0            to:10.11.0.6
    0     0 SNAT       0    --  *      vpeer   10.12.0.13           0.0.0.0/0            to:10.11.0.6

# 先不管这个方向
[root@20261117-wfq-kata-3 ~]# iptables -t nat -L AGENTENV-EGRESS-PROXY -n -v
Chain AGENTENV-EGRESS-PROXY (1 references)
 pkts bytes target     prot opt in     out     source               destination
```

**VM1**
```
[root@20261117-wfq-kata-3 ~]# ip addr show tap0 |grep 'inet ' |awk '{print $2}'
169.254.0.22/30
[root@20261117-wfq-kata-3 ~]# ip addr show vpeer |grep 'inet ' |awk '{print $2}'
10.12.0.5/31

[root@20261117-wfq-kata-3 ~]# ip route
default via 10.12.0.4 dev vpeer proto static
10.12.0.4/31 dev vpeer proto kernel scope link src 10.12.0.5
169.254.0.20/30 dev tap0 proto kernel scope link src 169.254.0.22

[root@20261117-wfq-kata-3 ~]# iptables -nvL -t nat
Chain PREROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    1    71 AGENTENV-EGRESS-PROXY  0    --  tap0   *       0.0.0.0/0            0.0.0.0/0     
  167 10020 DNAT       0    --  vpeer  *       0.0.0.0/0            10.11.0.2            to:169.254.0.21

Chain POSTROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    1    71 SNAT       0    --  *      vpeer   169.254.0.21         0.0.0.0/0            to:10.11.0.2
    0     0 SNAT       0    --  *      vpeer   10.12.0.5            0.0.0.0/0            to:10.11.0.2
    
# 先不管这个方向
[root@20261117-wfq-kata-3 ~]# iptables -t nat -L AGENTENV-EGRESS-PROXY -n -v
Chain AGENTENV-EGRESS-PROXY (1 references)
 pkts bytes target     prot opt in     out     source               destination
```

### host default namespace

veth ip
```
[root@20261117-wfq-kata-3 ~]# ip addr show veth-6 |grep 'inet ' |awk '{print $2}'
10.12.0.12/31
[root@20261117-wfq-kata-3 ~]# ip addr show veth-2 |grep 'inet ' |awk '{print $2}'
10.12.0.4/31
```

 路由:
```
[root@20261117-wfq-kata-3 ~]# ip route |grep -E 'veth-6|veth-2'
10.11.0.2 via 10.12.0.5 dev veth-2
10.11.0.6 via 10.12.0.13 dev veth-6
10.12.0.4/31 dev veth-2 proto kernel scope link src 10.12.0.4
10.12.0.12/31 dev veth-6 proto kernel scope link src 10.12.0.12
```


netfilter
```
[root@20261117-wfq-kata-3 ~]# iptables -nvL -t nat
Chain POSTROUTING (policy ACCEPT 0 packets, 0 bytes)
 pkts bytes target     prot opt in     out     source               destination
    3   226 MASQUERADE  0    --  *      *       10.11.0.0/16         0.0.0.0/0(将source网段的ip换成出口ip)
```