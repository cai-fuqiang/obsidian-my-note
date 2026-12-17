```
[root@A06-R08-I134-73-919XB72 pvm]# journalctl  --since "2026-12-07 15:27:33" |grep -E 'requesting vmm to update memory|resize virtio balloon size to'
Dec 07 15:27:40 A06-R08-I134-73-919XB72.JD.LOCAL kata[853733]: requesting vmm to update memory to 2048
Dec 07 15:27:40 A06-R08-I134-73-919XB72.JD.LOCAL kata[853733]: requesting vmm to update memory to 2048
Dec 07 15:27:40 A06-R08-I134-73-919XB72.JD.LOCAL kata[853733]: resize virtio balloon size to 32768
Dec 07 15:27:42 A06-R08-I134-73-919XB72.JD.LOCAL kata[853733]: requesting vmm to update memory to 34816
```

