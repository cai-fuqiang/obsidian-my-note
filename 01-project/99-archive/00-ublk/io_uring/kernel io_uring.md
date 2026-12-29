
# struct
## io_uring_ctx

| 成员                    | 类型             | 作用         |
| --------------------- | -------------- | ---------- |
| rings                 | io_rings       |            |
| sq_array              | u32            |            |
| sq_sqes               | io_uring_sqe * |            |
| sq_entries,cq_entries | unsigned       | sqe，cqe的数量 |
|                       |                |            |

# io_uring_setup
```cpp
io_uring_create
=> io_prepare_config
   //计算io_rings 数据结构大小
   => rings_size
=> io_allocate_scq_urings
   => 
```