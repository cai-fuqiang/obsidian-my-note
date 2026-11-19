# k8s节点
* 查看pod: `kubectl -n sandbox-instance get pod `
```
NAME                                        READY   STATUS    RESTARTS   AGE
sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod   2/2     Running   0          21h
```
* 查看容器
```
kubectl -n sandbox-instance get pod sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod -o jsonpath='{.spec.containers[*].name}'
```

* 查看pod所在节点: 
```
[root@jke-bj ~]# kubectl -n sandbox-instance get pod  -owide
NAME                                        READY   STATUS    RESTARTS   AGE   IP           NODE                         NOMINATED NODE   READINESS GATES
sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod   2/2     Running   0          21h   10.0.4.108   k8s-node-vmt7bd-iehyfcs3gh   <none>           <none>
[root@jke-bj ~]# kubectl -n sandbox-instance get node -owide |grep k8s-node-vmt7bd-iehyfcs3gh
k8s-node-vmt7bd-iehyfcs3gh    Ready                      <none>   35d   v1.36.4-1+7acf31f9   10.0.64.25    <none>            VesselOS 2.0 (LTS-SP2)   6.6.0-100.jd_b007.x86_64 (amd64)   containerd://2.3.1
```

# 计算节点常用命令
* 查看容器
```
[root@k8s-node-vmt7bd-iehyfcs3gh ~]# crictl ps
CONTAINER           IMAGE               CREATED             STATE               NAME                ATTEMPT             POD ID              POD
914692dfbb502       3a07bf13ae439       22 hours ago        Running             role-proxy          0                   fbfd5ca58567d       sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod
813371a395746       bd1f639f08b6d       22 hours ago        Running             runtime             0                   fbfd5ca58567d       sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod
```
*  显示name全部
```
crictl ps --no-trunc
CONTAINER                                                          IMAGE                                                                     CREATED             STATE               NAME                ATTEMPT             POD ID                                                             POD
914692dfbb5028b2fe19198e9cad74ee06a492335d57c8a7ec4efd7c4dd36c2d   sha256:3a07bf13ae4395c6fb27e6e7d0580cda106921424af06e1bbc7f76e7dd4eb40d   22 hours ago        Running             role-proxy          0                   fbfd5ca58567d56b8901abc3400674e421d01d9a02095e285d81251e2c001d8d   sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod
813371a395746b85787e6e96976cc9f8c366ac9080732324d7c374d1e423a4c4   sha256:bd1f639f08b6da46af4b7301552754a1c5fafa82df6587e906f4546de0176ae5   22 hours ago        Running             runtime             0                   fbfd5ca58567d56b8901abc3400674e421d01d9a02095e285d81251e2c001d8d   sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod

```

* 根据name 获取 snapshotter 信息
```
[root@k8s-node-vmt7bd-iehyfcs3gh ~]# ctr -n k8s.io containers info 813371a395746b85787e6e96976cc9f8c366ac9080732324d7c374d1e423a4c4 |  jq '{Snapshotter, SnapshotKey, Image}'
{
  "Snapshotter": "nydus",
  "SnapshotKey": "813371a395746b85787e6e96976cc9f8c366ac9080732324d7c374d1e423a4c4",
  "Image": "agentgrid-prod-cn-north-1.jcr.service.jdcloud.com/rt-6i5i9vny2b:v1"
}
```
* 查看挂载点信息: 最后一个参数从上面的 `SnapshotKey`获取
```
ctr -n k8s.io snapshots --snapshotter "nydus" mounts /tmp/rootfs "813371a395746b85787e6e96976cc9f8c366ac9080732324d7c374d1e423a4c4"
```
输出:
```
mount -t overlay overlay /tmp/rootfs -o workdir=/var/lib/containerd-nydus/snapshots/61119/work,upperdir=/var/lib/containerd-nydus/snapshots/61119/fs,lowerdir=/var/lib/containerd-nydus/snapshots/61118/mnt
```

查看 lower挂载点信息 :
```
[root@k8s-node-vmt7bd-iehyfcs3gh ~]# mount |grep /var/lib/containerd-nydus/snapshots/61118/mnt
rafs on /var/lib/containerd-nydus/snapshots/61118/mnt type fuse (ro,nosuid,nodev,noatime,user_id=0,group_id=0,default_permissions,allow_other,max_read=1052672)
```

找到相应发的 `nydusd`进程:
```
[#]~ ps aux |grep /var/lib/containerd-nydus/snapshots/61118/mnt
/usr/local/bin/nydusd fuse --config /var/lib/containerd-nydus/config/dbum34eb292bcsvnrlag/config.json --bootstrap /var/lib/containerd-nydus/snapshots/61118/fs/image/image.boot --mountpoint /var/lib/containerd-nydus/snapshots/61118/mnt --apisock /var/lib/containerd-nydus/socket/dbum34eb292bcsvnrlag/api.sock --log-level info --log-rotation-size 100 --log-file /var/lib/containerd-nydus/logs/dbum34eb292bcsvnrlag/nydusd.log --failover-policy resend
```

暂停`nydusd` 进程: (`gdb -p 54043`), 在容器中做文件io操作:
```
root@sandbox-rt-6i5i9vny2b-v1-32e5eac23327-pod:/# find /var -name "*"
```

`MicroVM`卡死, resume `nydusd` 后，上面命令继续运行。

# 结论
* MicroVM 容器根，是直接挂载 `virtiofs`, 该virtiofs 来自host上的overlay。
* host 上overlay lower，是fuse 挂载，fuse server 是独立的 nydusd 进程。（既没有使用dragonball (VMM) 内置nydus）。