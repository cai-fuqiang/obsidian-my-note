# 装机小系统选择

考虑到 目前 `arm64`基本上都是国产化硬件，使用 `openEuler` 作为 rootfs。

> [!note]
> 截止`2026-12-24`, 目前最新的`openeuler` 版本为 `openeuler-2403-sp4`, 使用该版本 。

软件细节如下:

| 软件名    | 链接                                                                                                                                                                        |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| rootfs | 直接copy qcow2的 rootfs<br><br>[具体链接](https://mirrors.jd.com/openeuler/openEuler-24.03-LTS-SP4/virtual_machine_img/aarch64/openEuler-24.03-LTS-SP4-aarch64.qcow2.xz)<br><br> |
| kernel | 上面qcow2中copy                                                                                                                                                              |
| initrd | 在上面qcow2 重新制作的虚拟机中重新制作initrd                                                                                                                                              |

# initrd 制作

> [!note] 可以在arm64 架构的机器上启动虚拟机，制作initrd，这样启动更快

## 启动脚本
```sh
qemu-system-aarch64 \
    -machine virt,accel=kvm,gic-version=host \
    -cpu host \
    -smp 8 \
    -m 4096 \
    -bios usr/share/edk2/aarch64/QEMU_EFI.fd \
    -drive file=openEuler-24.03-LTS-SP4-aarch64.qcow2,format=qcow2,if=none,id=disk0 \
    -device virtio-blk-pci,drive=disk0,bootindex=1 \
    -netdev user,id=internet,hostfwd=tcp:127.0.0.1:55558-:22 \
    -device virtio-net-pci,mac=50:54:11:00:10:46,netdev=internet,id=internet-dev \
    -nographic
```

## 制作initrd

将 [module-setup.sh](./module-setup.sh), [nfs-overlay.sh](./nfs-overlay.sh) 安装到虚拟机的下面目录:

`/usr/lib/dracut/modules.d/90nfs-overlay`

并执行
```sh
chmod +x 755 /usr/lib/dracut/modules.d/90nfs-overlay/*.sh
```

执行下面脚本重新生成initrd:
```sh
KVER=$(uname -r)
dracut --force --no-hostonly \
	--add "nfs nfs-overlay" \
	--add-drivers "overlay virtio_net virtio_pci" \
	/boot/initramfs-${KVER}-nfs-overlay.img "$KVER"
```

启动参数:

| 参数名称                | 值                        | 作用                                                                                                             |
| ------------------- | ------------------------ | -------------------------------------------------------------------------------------------------------------- |
| rd.nfs.overlay      | 0                        | 关闭overlay功能                                                                                                    |
| ^                   | 1                        | 开启overlay功能                                                                                                    |
| rd.nfs.overlay.size | 4G                       | tmpfs upper 大小                                                                                                 |
| rd.nfs.overlay.rw   | /etc/logs:/etc/instances | 将 <br>{nfsmount}/etc/logs<br>{nfsmount}/etc/instances<br><br>这些目录以bind的方式挂载到overlay rootfs中，当相于<br>可以写这个目录中的文件 |
# 制作rootfs

执行下面脚本挂载qcow2
```sh
#!/usr/bin/env bash
COM=$1
IMG=$(ls ./*.qcow*|grep -v -E 'disk1.qcow2|test.qcow2')

if [ "$IMG" == "" ];then
	echo
fi
echo $IMG
if [ "$COM" == "mount" ];then
	qemu-nbd -c /dev/nbd5 ${IMG}
        sleep 1
	#mount /dev/mapper/rocky-lvroot ./mnt/
	mount /dev/nbd1025p2 ./mnt/
	mount /dev/nbd1025p1 ./mnt/boot/
	# mount  -t proc none ./mnt/proc
	# mount  -t sysfs none ./mnt/sys
	# mount -o bind /dev ./mnt/dev
else
        # umount ./mnt/dev
        # umount ./mnt/sys
        # umount ./mnt/proc

	umount ./mnt/boot/
	umount ./mnt/
        qemu-nbd -d /dev/nbd1025
fi
```
执行下面命令打包 rootfs
```sh
cp -ar mnt openeuler-2403-sp4
tar cf openeuler-2403-sp4.tar openeuler-2403-sp4
```

# limitation

目前吸纳值