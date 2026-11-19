```
/home/user $ cat /proc/cmdline 
clocksource=kvm-clock console=ttyS1 earlyprintk=ttyS1 init=/usr/sbin/init ip=169.254.0.21::169.254.0.22:255.255.255.252:instance:eth0:off:127.0.0.1 ipv6.disable=1 module.sig_enforce panic=1 pci=off reboot=k rootflags=discard dragonball.device=4k@0xf0000000000:5 root=/dev/vda virtio_mmio.device=8K@0xd0000000:5 virtio_mmio.device=8K@0xd0002000:5 virtio_mmio.device=8K@0xd0004000:5 virtio_mmio.device=8K@0xd0006000:5 virtio_mmio.device=8K@0xd0008000:5 i8042.noaux i8042.nomux i8042.nopnp i8042.dumbkbd initcall_blacklist=reclaim_coldpgs_init initcall_blacklist=algif_aead_init
```
mount信息
```
/ $ ls -l /sys/devices/virtio-mmio-cmdline/virtio-mmio.*/virtio* |grep virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.0/virtio0:
lrwxrwxrwx 1 root root    0 Nov  5 13:26 driver -> ../../../../bus/virtio/drivers/virtio_blk
lrwxrwxrwx 1 root root    0 Nov  5 13:26 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.1/virtio1:
lrwxrwxrwx 1 root root    0 Nov  5 13:26 driver -> ../../../../bus/virtio/drivers/virtio_net
lrwxrwxrwx 1 root root    0 Nov  5 13:26 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.2/virtio2:
lrwxrwxrwx 1 root root    0 Nov  5 13:26 driver -> ../../../../bus/virtio/drivers/virtio_rng
lrwxrwxrwx 1 root root    0 Nov  5 13:26 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.3/virtio3:
lrwxrwxrwx 1 root root    0 Nov  5 13:26 driver -> ../../../../bus/virtio/drivers/vmw_vsock_virtio_transport
lrwxrwxrwx 1 root root    0 Nov  5 13:26 subsystem -> ../../../../bus/virtio
/sys/devices/virtio-mmio-cmdline/virtio-mmio.4/virtio4:
lrwxrwxrwx 1 root root    0 Nov  5 13:26 driver -> ../../../../bus/virtio/drivers/virtio_balloon
lrwxrwxrwx 1 root root    0 Nov  5 13:26 subsystem -> ../../../../bus/virtio
```