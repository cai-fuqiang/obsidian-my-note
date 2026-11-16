# /proc/cmdline
```
root@c-6aec51ef-13c07f8f-2159b8150e22:/# cat /proc/cmdline 
reboot=k earlyprintk=ttyS0 panic=1 agent.log_vport=1025 root=/dev/pmem0p1 rootflags=errors=remount-ro,dax ro rootfstype=ext4 clocksource=kvm-clock console=ttyS1 swiotlb=noforce quiet vsyscall=emulate sunrpc.tcp_slot_table_entries=128 init=/ostree/boot.1/LifseaOS/d1458f46b19eb957b070a65cf58c5120122fdee0d966fc90c32159dcb77b4313/0/usr/lib/ostree/ostree-prepare-root ostree=/ostree/boot.1/LifseaOS/d1458f46b19eb957b070a65cf58c5120122fdee0d966fc90c32159dcb77b4313/0 varetc-ro initcall_blacklist=tracer_init_tracefs,slab_sysfs_init,init_min_cache_kbytes,algif_aead_init pti=on mitigations=off memory_hotplug.skip_set_contiguous=1 memory_hotplug.parallel_hotplug_ratio=100 memory_hotplug.memmap_on_memory=1 module.sig_enforce systemd.unit=kata-containers.target systemd.mask=systemd-networkd.service systemd.mask=systemd-networkd.socket dragonball.device=4k@0xf0000000000:5 virtio_mmio.device=8K@0xd0000000:6 virtio_mmio.device=8K@0xd0002000:7 virtio_mmio.device=8K@0xd0004000:8 virtio_mmio.device=8K@0xd0006000:9 virtio_mmio.device=8K@0xd0008000:10 i8042.noaux i8042.nomux i8042.nopnp i8042.dumbkbd initcall_blacklist=reclaim_coldpgs_init
```

# mount
```
root@c-6aec51ef-13c07f8f-2159b8150e22:/# mount |grep -E 'vd|over|virtio'
c-6aec51ef-13c07f8f-2159b8150e22-rootfs on / type overlay (rw,relatime,lowerdir=/run/kata-containers/shared/containers/passthrough/c-6aec51ef-13c07f8f-2159b8150e22/rootfs_lower,upperdir=/run/builtin_wlayer/c-6aec51ef-13c07f8f-2159b8150e22/upper,workdir=/run/builtin_wlayer/c-6aec51ef-13c07f8f-2159b8150e22/work,index=off,volatile,userxattr)
kataShared on /.dockerenv type virtiofs (ro,relatime)
```

# virtio
```
root@c-6aec51ef-13c07f8f-2159b8150e22:/# ls -l /sys/devices/virtio-mmio-cmdline/virtio-mmio.*/virtio* |grep virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.0/virtio0:
lrwxrwxrwx 1 root root    0 Nov  5 13:15 driver -> ../../../../bus/virtio/drivers/virtio_blk
lrwxrwxrwx 1 root root    0 Nov  5 13:15 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.1/virtio1:
lrwxrwxrwx 1 root root    0 Nov  5 13:15 driver -> ../../../../bus/virtio/drivers/virtio_net
lrwxrwxrwx 1 root root    0 Nov  5 13:15 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.2/virtio2:
lrwxrwxrwx 1 root root    0 Nov  5 13:15 driver -> ../../../../bus/virtio/drivers/virtio_pmem
lrwxrwxrwx 1 root root    0 Nov  5 13:15 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.3/virtio3:
lrwxrwxrwx 1 root root    0 Nov  5 13:15 driver -> ../../../../bus/virtio/drivers/vmw_vsock_virtio_transport
lrwxrwxrwx 1 root root    0 Nov  5 13:15 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.4/virtio4:
lrwxrwxrwx 1 root root    0 Nov  5 13:15 driver -> ../../../../bus/virtio/drivers/virtiofs
lrwxrwxrwx 1 root root    0 Nov  5 13:15 subsystem -> ../../../../bus/virtio
```

# io write/read
write
```
root@c-6aec51ef-13c07f8f-2159b8150e22:/# cat /proc/interrupts |grep virtio        
  6:         26          0   IO-APIC   6-edge      virtio0
  7:          0       1664   IO-APIC   7-edge      virtio1
  8:          0          0   IO-APIC   8-edge      virtio2
  9:          0     114210   IO-APIC   9-edge      virtio3
 24:          0          0  PLATFORM-MSI   0-edge      virtio4-config
 25:          0          0  PLATFORM-MSI   1-edge      virtio4-hiprio
 26:          0      12905  PLATFORM-MSI   2-edge      virtio4-requests.0
root@c-6aec51ef-13c07f8f-2159b8150e22:/# dd if=/dev/zero of=/a.img bs=1M count=1024
1024+0 records in
1024+0 records out
1073741824 bytes (1.1 GB, 1.0 GiB) copied, 2.07913 s, 516 MB/s
root@c-6aec51ef-13c07f8f-2159b8150e22:/# cat /proc/interrupts |grep virtio
  6:        486          0   IO-APIC   6-edge      virtio0
  7:          0       1668   IO-APIC   7-edge      virtio1
  8:          0          0   IO-APIC   8-edge      virtio2
  9:          0     114511   IO-APIC   9-edge      virtio3
 24:          0          0  PLATFORM-MSI   0-edge      virtio4-config
 25:          0          0  PLATFORM-MSI   1-edge      virtio4-hiprio
 26:          0      12931  PLATFORM-MSI   2-edge      virtio4-requests.0
```

read
```
root@c-6aec51ef-13c07f8f-2159b8150e22:/# cat /proc/interrupts |grep virtio
  6:        977          0   IO-APIC   6-edge      virtio0
  7:          0       1676   IO-APIC   7-edge      virtio1
  8:          0          0   IO-APIC   8-edge      virtio2
  9:          0     115440   IO-APIC   9-edge      virtio3
 24:          0          0  PLATFORM-MSI   0-edge      virtio4-config
 25:          0          0  PLATFORM-MSI   1-edge      virtio4-hiprio
 26:          0      13007  PLATFORM-MSI   2-edge      virtio4-requests.0
root@c-6aec51ef-13c07f8f-2159b8150e22:/# find /var/ -name ^C
root@c-6aec51ef-13c07f8f-2159b8150e22:/# find / -name "*" > /dev/null
root@c-6aec51ef-13c07f8f-2159b8150e22:/# cat /proc/interrupts |grep virtio
  6:        977          0   IO-APIC   6-edge      virtio0
  7:          0       1678   IO-APIC   7-edge      virtio1
  8:          0          0   IO-APIC   8-edge      virtio2
  9:          0     115986   IO-APIC   9-edge      virtio3
 24:          0          0  PLATFORM-MSI   0-edge      virtio4-config
 25:        390          0  PLATFORM-MSI   1-edge      virtio4-hiprio
 26:          0      29104  PLATFORM-MSI   2-edge      virtio4-requests.0
```

# DAX
```
[    0.170206] virtiofs virtio4: virtio_fs_setup_dax: No cache capability
```

# mount dmesg
```
root@c-6aec51ef-13c07f8f-2159b8150e22:/# dmesg |grep -i mount
[    0.000000] Command line: reboot=k earlyprintk=ttyS0 panic=1 agent.log_vport=1025 root=/dev/pmem0p1 rootflags=errors=remount-ro,dax ro rootfstype=ext4 clocksource=kvm-clock console=ttyS1 swiotlb=noforce quiet vsyscall=emulate sunrpc.tcp_slot_table_entries=128 init=/ostree/boot.1/LifseaOS/d1458f46b19eb957b070a65cf58c5120122fdee0d966fc90c32159dcb77b4313/0/usr/lib/ostree/ostree-prepare-root ostree=/ostree/boot.1/LifseaOS/d1458f46b19eb957b070a65cf58c5120122fdee0d966fc90c32159dcb77b4313/0 varetc-ro initcall_blacklist=tracer_init_tracefs,slab_sysfs_init,init_min_cache_kbytes,algif_aead_init pti=on mitigations=off memory_hotplug.skip_set_contiguous=1 memory_hotplug.parallel_hotplug_ratio=100 memory_hotplug.memmap_on_memory=1 module.sig_enforce systemd.unit=kata-containers.target systemd.mask=systemd-networkd.service systemd.mask=systemd-networkd.socket dragonball.device=4k@0xf0000000000:5 virtio_mmio.device=8K@0xd0000000:6 virtio_mmio.device=8K@0xd0002000:7 virtio_mmio.device=8K@0xd0004000:8 v
[    0.086276] Kernel command line: reboot=k earlyprintk=ttyS0 panic=1 agent.log_vport=1025 root=/dev/pmem0p1 rootflags=errors=remount-ro,dax ro rootfstype=ext4 clocksource=kvm-clock console=ttyS1 swiotlb=noforce quiet vsyscall=emulate sunrpc.tcp_slot_table_entries=128 init=/ostree/boot.1/LifseaOS/d1458f46b19eb957b070a65cf58c5120122fdee0d966fc90c32159dcb77b4313/0/usr/lib/ostree/ostree-prepare-root ostree=/ostree/boot.1/LifseaOS/d1458f46b19eb957b070a65cf58c5120122fdee0d966fc90c32159dcb77b4313/0 varetc-ro initcall_blacklist=tracer_init_tracefs,slab_sysfs_init,init_min_cache_kbytes,algif_aead_init pti=on mitigations=off memory_hotplug.skip_set_contiguous=1 memory_hotplug.parallel_hotplug_ratio=100 memory_hotplug.memmap_on_memory=1 module.sig_enforce systemd.unit=kata-containers.target systemd.mask=systemd-networkd.service systemd.mask=systemd-networkd.socket dragonball.device=4k@0xf0000000000:5 virtio_mmio.device=8K@0xd0000000:6 virtio_mmio.device=8K@0xd0002000:7 virtio_mmio.device=8K@0xd0004
[    0.128936] Mount-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.129025] Mountpoint-cache hash table entries: 8192 (order: 4, 65536 bytes, linear)
[    0.212219] EXT4-fs (pmem0p1): mounted filesystem without journal. Opts: errors=remount-ro,dax
[    0.212251] VFS: Mounted root (ext4 filesystem) readonly on device 259:1.
[    0.212672] devtmpfs: mounted
[    0.499001] EXT4-fs (vda): mounted filesystem without journal. Opts: nobarrier,prjquota
```