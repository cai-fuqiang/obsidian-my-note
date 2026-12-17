---
share_link: https://39.107.100.184:3001/4pa6yupf#Rngx4o77piWd1JbU1ic8yw
share_updated: 2026-12-02T15:11:17+08:00
---
```sh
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