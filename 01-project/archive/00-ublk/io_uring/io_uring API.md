
* liburing API
	* `io_uring_queue_init_params()` 创建io_uring

# syscall

##  `io_uring_setup`
### 参数
#### io_uring_params

| 成员                  | 类型                | 作用                                                                                                                                                        |
| ------------------- | ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **io_uring_params** | <                 | <                                                                                                                                                         |
| flags               | __u32             |                                                                                                                                                           |
| sq_entries          |                   | SQ 可容纳的请求的数量                                                                                                                                              |
| cq_entries          |                   | CQ 可容纳的请求的数量,  默认是 sq_entries两倍<br><br>(为什么默认是两倍呢? 因为cq和sq 的生命周期不同，内核在消耗sqe后，用户态可能提交新的sqe，而如果用户一直不接收，就会导致cq中req ，比sq 队列深度多。所以可以接口允许将cq_entries 设置一个较大的值。) |
| sq_thread_cpu       |                   | SQPOLL 内核线程绑定的 CPU                                                                                                                                        |
| sq_thread_idle      |                   | SQPOLL 线程进入休眠前的空闲时间，单位 ms; ~={purple}见下面对 **IORING_SETUP_SQPOLL**的解释=~                                                                                    |
| resv`[3]`           |                   | 预留字段                                                                                                                                                      |
| sq_off              |                   | SQ Ring 成员的内存偏移等信息<br>CQ Ring 成员的内存偏移等信息<br>仅在`IORING_SETUP_NO_MMAP`包含有效信息                                                                                |
| cq_off              | io_sqring_offsets | ^                                                                                                                                                         |

* flags
	* **IORING_SETUP_NO_MMAP**: 在默认情况下, `io_uring` 会分配内核内存，caller 随后调用`mmap()`来映射这些内核分配的内存。如果设置了该flag， 
		* `p->cq_off.user_addr` 指向SQ/CQ ring
		* `p->sq_off.user_addr`: 指向`SQES`
	* **IORING_SETUP_NO_SQARRAY**：如果设置了这个标志，提交队列中的条目将会按顺序提交。换句话说，不在需要 split SQ ring和 SQES了，用户提交时，不再提交队列中的条目数组。
	* **IORING_SETUP_IOPOLL** :  **实现了一种 对 IO completion event 的 ==busy-waiting== 机制**。只有在支持轮询功能的文件系统/块设备才能用这个功能。(另外目前只有使用`O_DIRECT` flag 打开的文件描述符才能使用这个功能(用这种类型的文件描述符执行 `IORING_OP_{READ,WRITE}(V)(_FIXED)`))。当读/写请求被提交到 polled context, 应用程序必须通过调用`io_uring_enter()`来主动 poll CQ ring (~={cyan}我的理解是先陷入内核，内核主动polling device=~)
	* **IORING_SETUP_HYBRID_IOPOLL** : ~={cyan}hybrid 的意思是杂交=~, 这里的意思实际上是polling和interrupt混合 -- 基于iopoll 功能
	* **IORING_SETUP_SQPOLL** : 如果指定了该标志，该调用会创建一个内核线程来执行 SQ 的 polling 操作。**这样的好处是，`uring` 实例可以在==不进行任何内核上下文切换==的情况下进行I/O操作。即可以在==不执行任何系统调用==的情况下 submit/reap I/O**
		* `sq_thread_idle` 可以指定 内核sq polling 线程最大的 ms 。如果超过了这个值，内核线程不再polling，同时设置 `io_sq_ring` 中的 `IORING_SQ_NEED_WAKEUP` bit , 遇到这种情况时，应用程序需要调用 `io_uring_enter()` 来 唤醒内核线程。例如下面代码 :
     *  aaas
## io_sqring_offsets, io_cqring_offsets

| 成员                                          | 类型        | 作用                                                                                                                                                                                                                                      | 其他说明                                                                 |
| ------------------------------------------- | --------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| **io_sqring_offsets,io_cqring_offsets共有成员** | <         | <                                                                                                                                                                                                                                       |                                                                      |
| head                                        | `_u32`    | head,tail 就是ringbuffer头尾<br>**_对于sq来说_**<br>当tail在用户态提交新请求时自增，而head则在I/0成功被kernel提交时新增<br>**_对于cq来说_** #TODO<br><br>而可以用 {head,tail} & ring_mask来获取实际的index<br><br>`index = tail & ring_mask`                                           | 队列中这些成员信息在 mmap() buffer中的偏移<br>ptr=mmap()<br>head=ptr + sq_off.head |
| tail                                        | ^         | ^                                                                                                                                                                                                                                       | ^                                                                    |
| ring_mask                                   | ^         | ^                                                                                                                                                                                                                                       | ^                                                                    |
| ring_entries                                | `_u32`    | 待定                                                                                                                                                                                                                                      | ^                                                                    |
| user_addr                                   | `_u32`:IN | 仅在`IORING_SETUP_NO_MMAP`生效，用于用户态可以指定将该buffer用于内核io_rings, 而替代掉<br>使用mmap()映射内核内存                                                                                                                                                        |                                                                      |
| **io_sqring_offsets**                       | <         | <                                                                                                                                                                                                                                       |                                                                      |
| array                                       | `_u32`    | `array`和 `io_uring_params.sq_entries`用于获取后续`mmap()`的size参数:<br>`mmap(0,sq_off.array + sq_entries * sizeof(_u32),,,IORING_OFF_SQ_RING)`<br><br>注意 sqe 则通过该命令获取:<br>`mmap(0,sq_entries * sizeof(struct io_uring_sqe),,, IORING_OFF_SQES)` | 队列中这些成员信息在 mmap() buffer中的偏移<br>                                     |
| droped                                      | `_u32`    | 每当环形缓冲区                                                                                                                                                                                                                                 | ^                                                                    |
| **io_cqring_offsets**                       | <         | <                                                                                                                                                                                                                                       |                                                                      |
| overflow                                    |           |                                                                                                                                                                                                                                         | 队列中这些成员信息在 mmap() buffer中的偏移                                         |
| cqes                                        | `_u32`    | 标记了cqes 在`mmap()`中的位置，用于映射cqes队列.<br><br> `mmap(0, cq_off.cqes + cq_entries *`<br> `sizeof(struct io_uring_cqe), ,,,IORING_OFF_CQ_RING)`                                                                                                | ^                                                                    |

## io_uring_enter

### 参数

| 参数           | 类型           | 作用                                                                                                      | 其他说明 |
| ------------ | ------------ | ------------------------------------------------------------------------------------------------------- | ---- |
| fd           | unsigned int | io_uring 的文件描述符                                                                                         | -    |
| to_submit    | ^            | 指定需要从SQ中提交I/O的个数，不同的flags也赋予该变量其他的语义                                                                    |      |
| min_complete | ^            | 不同的flags有不同的解释                                                                                          |      |
| flags        | ^            | 见下                                                                                                      |      |
| sig          | sigset_t*    | 如果`sig`不为空，`io_uring_enter()`会首先调用`sig`所指向的signal mask 替换当前的signal mask. 等待事件在 CQ中完成，再恢复原来的signal mask. |      |
SQE使用下面的格式:
```cpp
/*
 * IO submission data structure (Submission Queue Entry)
 */
struct io_uring_sqe {
     __u8 opcode;        /* type of operation for this sqe */
     __u8 flags;         /* IOSQE_ flags */
     __u16     ioprio;        /* ioprio for the request */
     __s32     fd;       /* file descriptor to do IO on */
     union {
          __u64     off; /* offset into file */
          __u64     addr2;
          struct {
               __u32     cmd_op;
               __u32     __pad1;
          };
     };
     union {
          __u64     addr;     /* pointer to buffer or iovecs */
          __u64     splice_off_in;
          struct {
               __u32     level;
               __u32     optname;
          };
     };
     __u32     len;      /* buffer size or number of iovecs */
     union {
          __kernel_rwf_t rw_flags;
          __u32          fsync_flags;
          __u16          poll_events;   /* compatibility */
          __u32          poll32_events; /* word-reversed for BE */
          __u32          sync_range_flags;
          __u32          msg_flags;
          __u32          timeout_flags;
          __u32          accept_flags;
          __u32          cancel_flags;
          __u32          open_flags;
          __u32          statx_flags;
          __u32          fadvise_advice;
          __u32          splice_flags;
          __u32          rename_flags;
          __u32          unlink_flags;
          __u32          hardlink_flags;
          __u32          xattr_flags;
          __u32          msg_ring_flags;
          __u32          uring_cmd_flags;
          __u32          waitid_flags;
          __u32          futex_flags;
          __u32          install_fd_flags;
          __u32          nop_flags;
     };
     __u64     user_data;     /* data to be passed back at completion time */
     /* pack this to avoid bogus arm OABI complaints */
     union {
          /* index into fixed buffers, if used */
          __u16     buf_index;
          /* for grouped buffer selection */
          __u16     buf_group;
     } __attribute__((packed));
     /* personality to use, if used */
     __u16     personality;
     union {
          __s32     splice_fd_in;
          __u32     file_index;
          __u32     optlen;
          struct {
               __u16     addr_len;
               __u16     __pad3[1];
          };
     };
     union {
          struct {
               __u64     addr3;
               __u64     __pad2[1];
          };
          __u64     optval;
          /*
           * If the ring is initialized with IORING_SETUP_SQE128, then
           * this field is used for 80 bytes of arbitrary command data
           */
          __u8 cmd[0];
     };
};
```

| 成员     | 类型     | 作用  | 其他说明 |
| ------ | ------ | --- | ---- |
|        |        |     |      |
| opcode | `__u8` |     | 见下面  |
|        |        |     |      |
* `opcode` 类型
	* **IORING_OP_READV**, **IORING_OP_READV** : 和 `preadv2, pwritev2`类似。
	* **IORING_OP_READ_FIXED**, **IORING_OP_WRITE_FIXED**: 
	  从预映的缓冲区中读取数据，或者向这些缓冲区写入数据。
	* **IORING_OP_FSYNC**:
	   文件同步，类似于 `fsync()`, 可以使用 `off` , `len` 参数指定需要同步的文件范围。 
	* **IORING_OP_POLL_ADD**:  对提交队列中指定的文件描述符进行轮询。
	* **IORING_OP_POLL_REMOVE**: 删除或更新现有的轮询请求。
	* **IORING_OP_EPOLL_CTL**: 用于添加，删除或修改 `epoll()`中 interest list of
       epoll entries.
    * **IORING_OP_SENDMSG**, **IORING_OP_RECVMSG** : 类似于`sendmsg`, `recvmsg`
    * **IORING_OP_SEND**, **IORING_OP_RECV**: 类似于`send`, `recv`
    * **IORING_OP_TIMEOUT**, **IORING_OP_TIMEOUT_REMOVE**
    * **IORING_OP_ACCEPT**: 类似于`accept`
    * (省略太多这种接口，即使用io_uring接口替代原有的系统调用的接口)
    * ~={red}**_IORING_OP_URING_CMD_**=~:  提供了一种异步的，针对每个文件私有操作的功能，类似于`ioctl()`

     关与`opcode` 的细节见, [[#A.1 io_uring_sqe.opcode]]
# 参考链接
1. [man io_uring_setup](https://man7.org/linux/man-pages/man2/io_uring_setup.2.html)

# 附录
## A.1 io_uring_sqe.opcode

### 