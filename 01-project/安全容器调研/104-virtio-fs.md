# PCI driver
```cpp
static struct virtio_driver virtio_fs_driver = {
	...
	.probe			= virtio_fs_probe,
	...
}

virtio_fs_probe
=> virtio_fs_read_tag
   => virtio_cread_bytes(,,&tag_buf,)
   => memcpy(fs->tag, tag_buf)
=> virtio_fs_setup_vqs
   => virtio_cread_le(,,,&fs->num_request_queues)
   => fs->nvqs = VQ_REQUEST + fs->num_request_queues
   => virtio_fs_init_vq(&fs->vqs[VQ_HIPRIO], "hiprio", VQ_HIPRIO);
   => for(i = VQ_REQUEST; i < fs->nvqs; i++)
      \> sprintf(vq_name,,"request.%u", i - VQ_REQUEST);
      => virtio_fs_init_vq(&fs->vqs[i], vq_name, VQ_REQUEST)
      # 中断处理函数
      => callbacks[i] = virtio_fs_vq_done
      => names[i] = fs->vqs[i].name
   => virtio_find_vqs(,,,callbacks, names)
      => vdev->config->find_vqs() ## vp_modern_find_vqs
         # 将中断处理函数与MSI绑定
         => vp_find_vqs(vdev, nvqs, vqs, callbacks, names, ctx, desc);
# CPU 亲核性
=> virtio_fs_map_queues
   => for (q = 0; q < fs->num_request_queues; q++) {
	  => mask = vdev->config->get_vq_affinity(vdev, VQ_REQUEST + q);
	  => for_each_cpu(cpu, mask)
	     \> fs->map[cpu] = q
# DAX 功能
=> virtio_fs_setup_dax
# 根据virtio协议，将 virtio-device置为ready, 表示驱动已经初始化完成
   => have_cache = virtio_get_shm_region(
                            vdev,
							cache_reg,
                            VIRTIO_FS_SHMCAP_ID_CACHE);
      => vdev->config->get_shm_region
         => vp_get_shm_region
            => virtio_pci_find_shm_cap(, &bar, &offset, &len)
               => {
                    1. 遍历各个cap找到
                    cap.cfg_type == VIRTIO_PCI_CAP_SHARED_MEMORY_CFG
                      && cap.id == VIRTIO_FS_SHMCAP_ID_CACHE
                    的cap, 说明这个cap为 virtio-fs DAX 使用的
                    share memory cap
                    2. 获取 bar id, offset, 和 length 等值，需要注意
                       该值可能大于4G，需要从 virtio_pci_cap64中进一步获取
                       offset hi
                   }
         # 根据得到的bar id ， 找到该bar的phys_addr
         => phys_addr = pci_resource_start(pci_dev, bar);
         => region->len = len
         => region->addr = offset + phys_addr
   //in virtio_fs_setup_dax
   //在resources area 中，为这个设备申请资源
   => devm_request_mem_region
   => { //pgmap init
        pgmap = devm_kzalloc(, sizeof(*pgmap), )
        pgmap->type = MEMORY_DEVICE_FS_DAX;
        pgmap->range = (struct range) {
           .start = (phys_addr_t) cache_reg.addr,
     	   .end = (phys_addr_t) cache_reg.addr + cache_reg.len - 1,
     	}
      }
   //TODO: 我个人的理解是，分配struct page，以及分配虚拟地址空间（分配页表)
   => fs->window_kaddr = devm_memremap_pages(&vdev->dev, pgmap);
   => fs->dax_dev = alloc_dax(fs, &virtio_fs_dax_ops)
=> virtio_device_ready
//kobject 相关操作，先不关注
=> virtio_fs_add_instance
   => kobject_add(&fs->kobj, NULL, "%d", vdev->index)
   => sysfs_create_link(&fs->kobj, &vdev->dev.kobj, "device")
   => list_add_tail(&fs->list, &virtio_fs_instances)
```

virtio_fs_init_vq:
```cpp
virtio_fs_init_vq
=> if (vq_type == VQ_REQUEST)
   \> INIT_WORK(&fsvq->done_work, virtio_fs_requests_done_work);
   => INIT_DELAYED_WORK(&fsvq->dispatch_work,
	    virtio_fs_request_dispatch_work);
>> else
   \> INIT_WORK(&fsvq->done_work, virtio_fs_hiprio_done_work);
    => INIT_DELAYED_WORK(&fsvq->dispatch_work,
         virtio_fs_hiprio_dispatch_work);
```
# fill super

```cpp
vfs_get_tree
# 根据tag 找到相应的virtio_fs， 所以tag是唯一表示virtio fs 实例的地方
=> fs = virtio_fs_find_instance(tag: fsc->source);
=> fc = kzalloc(sizeof(struct fuse_conn), GFP_KERNEL);
# 这个比较关键, 这个为virtiofs和 fuse dev 链接的点，将 virtiofs 作为数据
# 请求出口
=> fuse_conn_init(fc, fm, fsc->user_ns, &virtio_fs_fiq_ops, fs);
=> fm = kzalloc(sizeof(struct fuse_mount), GFP_KERNEL);
=> virtio_fs_fill_super(sb, fsc);
   # 为每一个 vq 分配一个 fuse_dev
   => for (i = 0; i < fs->nvqs; i++)
      => fsvq->fud = fuse_dev_alloc();
   # 没有设置FUSE_DAX_NEVER, 并且该virtio-fs有开启了DAX，默认使用DAX 
   => if (ctx->dax_mode != FUSE_DAX_NEVER && !fs->dax_dev)
      \> ctx->dax_dev = fs->dax_dev
   => err = fuse_fill_super_common(sb, ctx);
      => fuse_sb_defaults(sb);
         # 这个非常关键, 在fill supper时，直接将superblock 完全设置成了一个
         # fuse文件系统
         => sb->s_magic = FUSE_SUPER_MAGIC;
         => sb->s_op = &fuse_super_operations;
         # 为该fuse 设备增加control 相关目录
         => err = fuse_ctl_add_conn(fc);
         => list_add_tail(&fc->entry, &fuse_conn_list);
         => # 初始化root dentry
            {
               # get inode
               => fuse_get_root_inode(sb, ctx->rootmode) 
               # get dentry
               => root_dentry = d_make_root(root);
               => sb->s_root = root_dentry;
            }
      # 初始化dax
      => fuse_dax_conn_alloc
```

## fuse_file_read_iter
```cpp
fuse_file_read_iter
=> if (FUSE_IS_DAX(inode))
   \> fuse_dax_read_iter
=> 	if (!(ff->open_flags & FOPEN_DIRECT_IO))
		return fuse_cache_read_iter(iocb, to);
	else
		return fuse_direct_read_iter(iocb, to);
```

`fuse_cache_read_iter`
```cpp
fuse_cache_read_iter
# 找到fc
=> struct fuse_conn *fc = get_fuse_conn(inode);
=> return generic_file_read_iter(iocb, to);

...

# fuse_read_folio/fuse_readahead
# 未了简单，我们读 fuse_read_folio 代码

fuse_read_folio
=> fuse_do_readpage
   => fuse_io_args = {.ap.pages=&pages, .ap.desc = &desc}
   # 初始化fuse_args
   => fuse_read_args_fill
      => init args->nodeid,  args->in_args
   # 将args转换为req(其实req里面还有args，就感觉这块特别乱套)
   => fuse_args_to_req
   => __fuse_request_send
      => queue_request_and_unlock
         # 将其加入 fuse_iqueue
         => list_add_tail(&req->list, &fiq->pending);
         # virtio_fs_wake_pending_and_unlock,
         => wake_pending_and_unlock
         # 等待IO完成
         => request_wait_answer
            => wait_event_interruptible(req->waitq,
		         test_bit(FR_FINISHED, &req->flags));

virtio_fs_wake_pending_and_unlock
# 将request 先加入到 fs->vqs[queue_id].vq
# (queue_id 根据当前cpu 来获取)
=> ret = virtio_fs_enqueue_req(fsvq, req, false);
=> if ret < 0 
   # 如果队列满了，就先加到软队列中 fsvq->queued_reqs
   \> if (ret == -ENOMEM || ret == -ENOSPC)
      # dispatch work 会延后处理 queue_reqs
      \> schedule_delayed_work(&fsvq->dispatch_work,
	         msecs_to_jiffies(1));
```

而当`virtio-fs`的`fuse`请求完成时，则通过中断通知cpu，kernel 再次遍历vring 获取完成的请求, 前面提到中断的处理函数为: `virtio_fs_vq_done`
```cpp
virtio_fs_vq_done
=> schedule_work(&fsvq->done_work); ## virtio_fs_requests_done_work
   => virtio_fs_requests_done_work
      => virtqueue_get_buf() ## get req  to a list -- reqs
      => 遍历 reqs
         => virtio_fs_request_complete(req, fsvq);
            # 最终回到 fuse_request_end
            => fuse_request_end(req)
               # 忽略很多分支。SYNC的请求需要被唤醒
               => wake_up(&req->waitq);
```


