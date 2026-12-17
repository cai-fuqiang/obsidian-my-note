---
share_link: https://39.107.100.184:3001/l639i1np#I3wE9Mo5tor0C0oSmFSsYQ
share_updated: 2026-12-02T15:13:19+08:00
---
```sh
#!/bin/bash
set -euo pipefail

BR=br-vm
SUBNET=10.203.0.0/24
GATEWAY=10.203.0.1

GUEST_IP=192.168.250.21
TAP_IP=192.168.250.22

IPT=iptables

# 自动获取访问外网所使用的网卡
WAN=$(ip -4 route get 8.8.8.8 | \
    awk '{for(i=1;i<=NF;i++) if($i=="dev"){print $(i+1);exit}}')

echo "Host external interface: $WAN"

modprobe tun

# ==========================================
# 1. 创建 Host Bridge
# ==========================================

ip link add "$BR" type bridge
ip addr add "$GATEWAY/24" dev "$BR"
ip link set "$BR" up

# Host 开启 IP 转发
sysctl -w net.ipv4.ip_forward=1

# ==========================================
# 2. 创建 VM Network Namespace
# ==========================================

create_vm_net()
{
    local NS=$1
    local VETH=$2
    local OUT_IP=$3

    # 创建 namespace
    ip netns add "$NS"

    # 创建 veth pair
    ip link add "$VETH" type veth peer name "${VETH}-peer"

    # Host 侧 veth 加入 bridge
    ip link set "$VETH" master "$BR"
    ip link set "$VETH" up

    # 另一端放入 namespace
    ip link set "${VETH}-peer" netns "$NS"

    ip -n "$NS" link set "${VETH}-peer" name eth0
    ip -n "$NS" link set lo up

    ip -n "$NS" addr add "$OUT_IP/24" dev eth0
    ip -n "$NS" link set eth0 up

    # 创建 TAP
    ip netns exec "$NS" ip tuntap add dev tap0 mode tap

    ip -n "$NS" addr add "$TAP_IP/30" dev tap0
    ip -n "$NS" link set tap0 up

    # 设置默认路由
    ip -n "$NS" route add default via "$GATEWAY" dev eth0

    # 开启 namespace 内的 IP 转发
    ip netns exec "$NS" sysctl -w net.ipv4.ip_forward=1

    # ======================================
    # SNAT: Guest -> External
    # ======================================

    ip netns exec "$NS" "$IPT" -t nat -A POSTROUTING \
        -s "$GUEST_IP/32" \
        -o eth0 \
        -j SNAT --to-source "$OUT_IP"

    # ======================================
    # DNAT: External -> Guest
    # ======================================

    ip netns exec "$NS" "$IPT" -t nat -A PREROUTING \
        -i eth0 \
        -d "$OUT_IP/32" \
        -j DNAT --to-destination "$GUEST_IP"

}

create_vm_net vm-a veth-a 10.203.0.7
create_vm_net vm-b veth-b 10.203.0.8

# ==========================================
# 3. Host 外网 NAT
# ==========================================

# 同网段通信，不进行 SNAT
"$IPT" -t nat -A POSTROUTING \
    -s "$SUBNET" \
    -d "$SUBNET" \
    -j ACCEPT

"$IPT" -t nat -A POSTROUTING \
    -s "$SUBNET" \
    -o "$WAN" \
    -j MASQUERADE

echo "Network setup completed."
```