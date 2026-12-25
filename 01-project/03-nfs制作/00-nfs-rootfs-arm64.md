 基于 openeuler 2403 
```
KVER=$(uname -r)

dracut \
    --force \
    --no-hostonly \
    --add "nfs" \
    --add-drivers "virtio_net virtio_mmio virtio_pci nfs" \
    /boot/initramfs-${KVER}-nfs.img \
    "${KVER}"
```


编辑 `/etc/exports` 增加
```
/srv/nfs/openeuler-2403-sp4 *(rw,sync,no_subtree_check,no_root_squash)
```
