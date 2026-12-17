---
share_link: https://39.107.100.184:3001/q9zcibx1#x1dXB38eforHY64tX7pLpg
share_updated: 2026-12-02T15:11:57+08:00
---
```sh
#!/bin/bash
set -euo pipefail

BR=br-vm
SUBNET=10.203.0.0/24
IPT=${IPT:-iptables}

WAN=${WAN:-$(ip -4 route get 8.8.8.8 | \
    awk '{for(i=1;i<=NF;i++) if($i=="dev"){print $(i+1);exit}}')}

NAMESPACES=(vm-a vm-b)
VETHS=(veth-a veth-b)

# 检查 root 权限
if [ "$(id -u)" -ne 0 ]; then
    echo "Please run as root."
    exit 1
fi

# 判断 namespace 是否存在
ns_exists()
{
    ip netns list | awk '{print $1}' | grep -Fxq "$1"
}

# 删除指定 iptables 规则，支持重复执行
delete_rule()
{
    local table=$1
    local chain=$2
    shift 2

    while "$IPT" -t "$table" -C "$chain" "$@" 2>/dev/null
    do
        "$IPT" -t "$table" -D "$chain" "$@"
    done
}

# ==========================================
# 1. 检查 namespace 中是否还有进程
# ==========================================

for ns in "${NAMESPACES[@]}"
do
    if ns_exists "$ns"; then
        pids=$(ip netns pids "$ns")

        if [ -n "$pids" ]; then
            echo "ERROR: Namespace $ns still has processes:"
            ps -fp $(echo "$pids" | xargs)
            echo "Please stop these processes first."
            exit 1
        fi
    fi
done

# ==========================================
# 2. 删除 Host NAT 规则
# ==========================================

echo "[1/4] Removing Host NAT rules..."

delete_rule nat POSTROUTING \
    -s "$SUBNET" \
    -o "$WAN" \
    -j MASQUERADE

# ==========================================
# 3. 删除 Host FORWARD 规则
# ==========================================

echo "[2/4] Removing Host FORWARD rules..."

delete_rule filter FORWARD \
    -i "$BR" \
    -o "$WAN" \
    -s "$SUBNET" \
    -j ACCEPT

delete_rule filter FORWARD \
    -i "$WAN" \
    -o "$BR" \
    -d "$SUBNET" \
    -m conntrack --ctstate ESTABLISHED,RELATED \
    -j ACCEPT

delete_rule filter FORWARD \
    -i "$BR" \
    -o "$BR" \
    -s "$SUBNET" \
    -d "$SUBNET" \
    -j ACCEPT

# 删除可能额外添加的外部访问规则
delete_rule filter FORWARD \
    -i "$WAN" \
    -o "$BR" \
    -d "$SUBNET" \
    -j ACCEPT

# ==========================================
# 4. 删除 namespace
# ==========================================

echo "[3/4] Removing network namespaces..."

for ns in "${NAMESPACES[@]}"
do
    if ns_exists "$ns"; then
        echo "Deleting namespace: $ns"
        ip netns del "$ns"
    fi
done

# ==========================================
# 5. 清理残留 Veth 和 Bridge
# ==========================================

echo "[4/4] Removing network interfaces..."

for dev in "${VETHS[@]}"
do
    if ip link show "$dev" >/dev/null 2>&1; then
        ip link del "$dev"
    fi
done

if ip link show "$BR" >/dev/null 2>&1; then
    ip link set "$BR" down
    ip link del "$BR"
fi

echo "Network cleanup completed."
```