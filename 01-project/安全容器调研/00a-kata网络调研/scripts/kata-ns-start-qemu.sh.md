---
share_link: https://39.107.100.184:3001/6775w056#3rsljyUza59M1uoT8YddhQ
share_updated: 2026-12-02T15:12:03+08:00
---
```sh
IMG=openEuler-24.03-LTS-x86_64.qcow2
/export/wfq/qemu-wang-upstream/build/qemu-system-x86_64  \
    -name guest=centos8 \
    -enable-kvm \
    -m 16384,maxmem=64G \
    -smp 32,maxcpus=32,cores=32,threads=1,sockets=1  \
    -nodefaults -boot strict=on     		 \
	-name wang_rocky,debug-threads=on 		 \
    -cpu host       \
    -boot strict=on \
	-bios /usr/share/edk2/ovmf/OVMF.fd \
	-device virtio-blk-pci,drive=drv0,num-queues=4,iothread=iothread0 \
	-drive file=$(pwd)/${IMG},if=none,id=drv0,format=qcow2,aio=native,cache=none\
	-object iothread,id=iothread0 \
	-object iothread,id=iothread1 \
    -msg timestamp=on \
    -nographic   \
	-device pci-bridge,id=bridge0,chassis_nr=3,addr=0x14 \
    -usb \
	-netdev tap,id=net0,ifname=tap0,script=no,downscript=no \
	-device virtio-net-pci,netdev=net0,mac=52:54:00:12:34:56 \
    -serial telnet:localhost:66669,server,nowait -gdb tcp::1237 \
	-monitor stdio
```