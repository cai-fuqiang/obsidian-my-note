# 实验记录以及代码分析

## 实现步骤
1. 执行 `ublk.loop add -t loop -f a.img` 
   执行后，server端打印 ,并且阻塞
  ```
  [root@A06-R08-I134-73-919XB72 ublksrv]# ./ublk.loop add -t loop -f a.img
  dev id 1: nr_hw_queues 1 queue_depth 128 block size 4096 dev_capacity 2097152
  	max rq size 524288 daemon pid 11475 state LIVE
  	flags 0x26042 [ URING_CMD_COMP_IN_TASK CMD_IOCTL_ENCODE PER_IO_DAEMON BUF_REG_OFF_DAEMON SAFE_STOP_DEV ]
  	ublkc: 239:1 ublkb: 259:1 owner: 0:0
  	queue 0: tid 11495 affinity(10 )
  	target {"backing_file":"a.img","dev_size":1073741824,"direct_io":1,"name":"loop","offset":0,"type":0}
  ```

2. 此时通过lsblk查看发现多了一个`block`设备
```
NAME   MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
...
ublkb0 259:0    0     1G  0 disk
```
3. 查看`/dev/ublk*` 有哪些文件.
```
[root@A06-R08-I134-73-919XB72 openeuler-2403-sp3]# ls /dev/ublk*
/dev/ublkb0  /dev/ublkc0  /dev/ublk-control
```

> [!quote] 关于这些设备文件的作用，见 [[00-ublk]]

## 代码分析

dev add 相关代码
```cpp
ublksrv_cmd_dev_add
// 将参数解析到 ublksrv_dev_data 数据结构中
=> ublksrv_parse_add_opts(&data, &evtfd, argc, argv);
// 根据data，获取 ublksrv_ctrl_dev 数据结构
=> dev = ublksrv_ctrl_init(&data);
   => __ublksrv_ctrl_init
      => 初始化各个成员，包括dev_info, data等
      // 这个比较关键, 初始化与该设备交互的 io_uring
      => ublksrv_setup_ring_params(&p,);
	     io_uring_queue_init_params(32, &dev->ring, &p);
=> ublksrv_ctrl_add_dev
   => _ublksrv_ctrl_add_dev(, UBLK_U_CMD_ADD_DEV)
      //从io_uring中拿到一个空闲请求.
      => sqe = ublksrv_alloc_sqe(&dev->vring)
      // 初始化该 sqe, 通过指定 sqe->fd 决定要将sqe 发送给ublk-control
      // 文件
      => ublksrv_ctrl_init_cmd(dev, sqe, data);
         => sqe->fd = dev->ctrl_fd;
         => 根据 data 相关字段初始化 cmd
         //关联{sqe ,cmd}
         => io_uring_sqe_set_data(sqe, cmd);
      // request 提交
      => io_uring_submit_and_wait(&dev->ring, 1);
=> ublksrv_start_daemon
   => ublksrv_device_handler
      //初始化 ublksrv_dev, 打开 /dev/ublkcXXX
      => dev::ublksrv_dev = ublksrv_dev_init()
         => dev->cdev_fd = open("/dev/ublkcXXX", ...)
      //为每个队列创建线程
      => for(i = 0; i < dinfo->nr_hw_queues; i++) {
             info_array[i].dev = dev;
             info_array[i].qid = i;
             info_array[i].queue_sem = &queue_sem;
             pthread_create(&info_array[i].thread, NULL,
                ublksrv_queue_handler,
                &info_array[i]);
         }
```

`ublksrv_queue_handler` 代码:
```cpp
ublksrv_queue_handler
=> q = ublksrv_queue_init_flags(dev, q_id, ....)
   # 申请 _ublksrv_queue
   => q = (struct _ublksrv_queue *)malloc(
			sizeof(struct _ublksrv_queue) +
			sizeof(struct ublk_io) * nr_ios);
   => dev->__queues[q_id] = q;
   //cdev_fd是打开的 /dev/ublkcXXX
   //这里是执行mmap
   => q->io_cmd_buf = mmap(0, cmd_buf_size, PROT_READ,
		MAP_SHARED | MAP_POPULATE, dev->cdev_fd, off);
   => for (i=0; i < nr_ios; i++) {
         //申请buf_addr, 为提交sqe FETCH 作准备
         posix_memalign(&q->ios[i].buf_addr, getpagesize(), io_buf_size);
         //对应FETCH SQE 的flag
         q->ios[i].flags = UBLKSRV_NEED_FETCH_RQ | UBLKSRV_IO_FREE;
         //！！！这个不知道什么作用
         q->ios[i].data.private_data = malloc(io_data_size);
         q->ios[i].data.tag = i;
         //关联ublk_io 和 ublksrv_io_desc
         q->ios[i].data.iod = ublksrv_get_iod(q, i);
      }
    # 设置cq 队列深度
    => 	ublksrv_setup_ring_params(&p, cq_depth, flags);
	    ret = io_uring_queue_init_params(ring_depth, &q->ring, &p);
	# 提交fetch cmd
	=> 	ublksrv_submit_fetch_commands(q);
	    => for (i = 0; i < q->q_depth; i++)
	       => cmd_op = UBLK_IO_FETCH_REQ;
	       => sqe = ublksrv_alloc_sqe(&q->ring);
	       //从sqe得到 cmd
	       => cmd = (struct ublksrv_io_cmd *)ublksrv_get_sqe_cmd(sqe);
	       => cmd->tag	= tag;
	       //!!在这里赋值前面申请的buf_addr
	       => cmd->addr = io->buf_addr
	       => cmd->q_id	= q->q_id;
	       //!!!!!TODO这个不知道什么作用
	       => user_data = build_user_data(tag, _IOC_NR(cmd_op), 0, 0);
	          io_uring_sqe_set_data64(sqe, user_data);
	       => q->cmd_inflight += 1;
	# 这个待查看
	=> __ublksrv_queue_event()
# 根据队列id设置亲和性
=> ublk_set_queue_pthread_affinity(cdev, q_id)
//通知主线程该进程已经启动
=> sem_post(info->queue_sem);
=> do {
       //循环处理IO
	   ublksrv_process_io()
	   => ret = io_uring_submit_and_wait_timeout(&q->ring, &cqe,...);
	   => ublksrv_reap_events_uring(&q->ring)
	      => io_uring_for_each_cqe(r, head, cqe)
	         => ublksrv_handle_cqe()
   } while(1)
   
ublksrv_handle_cqe
=> if (cqe->res == UBLK_IO_RES_OK)
   //成功获取到请求可以直接调用
   => loop_handle_io_async
      => __loop_handle_io_async
         => loop_queue_tgt_io
            # 读写请求走这个路径
            => loop_queue_tgt_rw
               => lo_rw
                  => io_uring_prep_rw
      => ublksrv_complete_io 
-> else (cqe_res == UBLK_IO_RES_NEED_GET_DATA)
   #  还需要获取写数据
   => io->flags |= UBLKSRV_NEED_GET_DATA | UBLKSRV_IO_FREE;
   #  其实就是在搞一个请求 放到uring中 : UBLK_IO_NEED_GET_DATA
   => ublksrv_queue_io_cmd(q, io, tag);
   => ublksrv_tgt_process_cqe
```

# 相关数据结构
## ublksrv_ctrl_dev

> [!note] 用于管理 `ublk-control`

| 成员       | 类型                    | 作用                           |
| -------- | --------------------- | ---------------------------- |
| ring     | io_uring              | 通过io_uring机制和ublk-control 交互 |
| ctrl_fd  | int(FD)               | `ublk-control`文件的文件描述符       |
| dev_info | ublksrv_ctrl_dev_info | 可能给内核用的cmd  data??           |
| data     | ublksrv_ctrl_data *   | 待调研                          |
| tgt_type | char*                 | 后端存储类型, 例如 "nbd", "loop"     |


# 附录
# A.1 常用命令行
* add one ublk-null disk
```
ublk add -t loop null
```
* add one ublk-loop **==local file== backend**
```
ublk add -t -f loop a.img
```
* remove one ublk disk
```
ublk del -n 0 # remove /dev/ublkd0
ublk del -a # remove all
```
* list ublk devices
```
ublk list
ublk list -v # 获取更多信息
```