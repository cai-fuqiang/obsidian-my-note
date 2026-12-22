---
share_link: https://39.107.100.184:3001/q6kjn3bo#FThyr8K1yloILA6KJRiGtw
share_updated: 2026-12-18T15:25:53+08:00
---
我们调试下, `ext4` 和 `fuse` 作为overlay的底座，查看下两者差异:

# ext4提供upper
## 创建软连接
首先, 我们将程序停在创建软连接后, 查看overlay 目录

```
crash> struct dentry.d_parent,d_name.name ffff8b51058795c0
  d_parent = 0xffff8b5105878b40,
  d_name.name = 0xffff8b51058795f8 "file.txt"
crash> struct dentry.d_children,d_name.name 0xffff8b5105878b40
  d_children = {
    first = 0xffff8b4e4eec6398
  },
  d_name.name = 0xffff8b5105878b78 "hardlink-test"
```

找到了目录 `hardlink-test`, 此时，我们需要找到所有的child
```
crash> list 0xffff8b4e4eec6398 -l dentry.d_sib -s dentry.d_name.name,d_inode
ffff8b4e4eec6398
  d_name.name = 0xffff8b4e4eec6338 "link1.txt"
  d_inode = 0xffff8b4ed3bfd520,
ffff8b5105878098
  d_name.name = 0xffff8b5105878038 "tmp.txt"
  d_inode = 0x0,
ffff8b5105879658
  d_name.name = 0xffff8b51058795f8 "file.txt"
  d_inode = 0xffff8b4ed3bfd520,
```

> [!question] 这里不知道为什么有 `tmp.txt`, 但是不影响我们分析

此时有两个文件`link1.txt`, `file.txt`, 这两个文件同时指向 一个 `inode`(这符合硬链接的语义)。

我们查看下这个 `inode` 对应的 `ovl_inode`
```
crash> struct ovl_inode.__upperdentry 0xffff8b4ed3bfd500
  __upperdentry = 0xffff8b4e4eec7b00,
crash> struct dentry.__d_name.name,d_sb 0xffff8b4e4eec7b00
  __d_name.name = 0xffff8b4e4eec7b38 "file.txt"
  d_sb = 0xffff8b4e02de0800,
crash> super_block.s_sysfs_name 0xffff8b4e02de0800
  s_sysfs_name = "sda3\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000\000",
```

可以看到已经指向了位于`sda3`的upper上的目录了。我们遍历下这个`file.txt`的父目录的所有文件。
```
crash> struct dentry.d_children,__d_name.name 0xffff8b5105878180
  d_children = {
    first = 0xffff8b4e4eec6818
  },
  __d_name.name = 0xffff8b51058781b8 "hardlink-test"
```

符合预期，继续遍历流程:
```
crash> list 0xffff8b4e4eec6818 -l dentry.d_sib -s dentry.__d_name.name,d_inode
ffff8b4e4eec6818
  __d_name.name = 0xffff8b4e4eec67b8 "link1.txt"
  d_inode = 0xffff8b5e16f580e8,
ffff8b4e4eec7b98
  __d_name.name = 0xffff8b4e4eec7b38 "file.txt"
  d_inode = 0xffff8b5e16f580e8,
```

> [!info] 有两个文件。两个文件共享`inode`

## rename结束
继续执行，直到软连接结束 :
```
crash> struct dentry.__d_name.name,d_parent ffff8b51058795c0
  __d_name.name = 0xffff8b51058795f8 "file.txt"
  d_parent = 0xffff8b5105878b40,
crash> struct dentry.__d_name.name,d_children 0xffff8b5105878b40
  __d_name.name = 0xffff8b5105878b78 "hardlink-test"
  d_children = {
    first = 0xffff8b5f9c120518
  },
  
crash> list 0xffff8b5f9c120518 -l dentry.d_sib -s dentry.__d_name.name,d_inode
ffff8b5f9c120518
  __d_name.name = 0xffff8b5f9c1204b8 "tmp.txt"
  d_inode = 0x0,
ffff8b5105878098
  __d_name.name = 0xffff8b5105878038 "file.txt"
  d_inode = 0xffff8b4ed3bf9420,
ffff8b4e4eec6398
  __d_name.name = 0xffff8b4e4eec6338 "link1.txt"
  d_inode = 0xffff8b4ed3bfd520,
```

> [!warning] `link` 和 `file` 指向了不同的`inode`, 我们分别来看下这两个inode

**file.txt**
```
crash> ovl_inode.__upperdentry 0xffff8b4ed3bf9400
  __upperdentry = 0xffff8b5f852e6900,

crash> struct dentry.d_inode,__d_name.name,d_parent 0xffff8b5f852e6900
  d_inode = 0xffff8b5f9c258d18,
  __d_name.name = 0xffff8b5f852e6938 "file.txt"
  d_parent = 0xffff8b5105878180,
```
**link1.txt**
```
crash> ovl_inode.__upperdentry 0xffff8b4ed3bfd500
  __upperdentry = 0xffff8b4e4eec7b00,
crash> struct dentry.d_inode,__d_name.name,d_parent 0xffff8b4e4eec7b00
  d_inode = 0xffff8b5e16f580e8,
  __d_name.name = 0xffff8b4e4eec7b38 "file.txt"
  d_parent = 0xffff8b5105878180,
```

> [!success] 两个 `ovl_inode` 指向了不同的 `upper dentry`,  这两个 `dentry` 
> * 名字相同
> * `d_parent`相同 !(父目录相同) 
> * **但是 指向的 ==inode 不同==**

我们直接来看下父目录中有哪些文件
```
crash> struct dentry.__d_name.name,d_children 0xffff8b5105878180
  __d_name.name = 0xffff8b51058781b8 "hardlink-test"
  d_children = {
    first = 0xffff8b5f852e6998
  },
  
crash> list 0xffff8b5f852e6998 -l dentry.d_sib -s dentry.__d_name.name,d_inode
ffff8b5f852e6998
  __d_name.name = 0xffff8b5f852e6938 "file.txt"
  d_inode = 0xffff8b5f9c258d18,
ffff8b4e4eec6818
  __d_name.name = 0xffff8b4e4eec67b8 "link1.txt"
  d_inode = 0xffff8b5e16f580e8,
ffff8b4e4eec7b98
  __d_name.name = 0xffff8b4e4eec7b38 "file.txt"
  d_inode = 0xffff8b5e16f580e8,
```

有三个!

* 第一个`file.txt`: 对应overlay 中的  `file.txt` 文件。**这个inode 是==新创建的==**
* `link1.txt`: 在`overlayfs`中 无对应项。**并且,  和第一个 `file` inode 相同, 并且，是老的(rename之前 file.txt, link1.txt) 的inode**
* 第二个 `file.txt`: 对应overlay 中的 `link1.txt`文件,  **和 `upper/link1.txt` 共享inode**

# fuse 提供 upper

## 创建软连接

同样，先找到 `file.txt` 的parent dentry，然后遍历:
```
crash> struct dentry.__d_name.name,d_parent ffff8b4dc693e240
  __d_name.name = 0xffff8b4dc693e278 "file.txt"
  d_parent = 0xffff8b4f43d3fbc0,
crash> struct dentry.d_name.name,d_children 0xffff8b4f43d3fbc0
  d_name.name = 0xffff8b4f43d3fbf8 "hardlink-test"
  d_children = {
    first = 0xffff8b4f8a213d18
  },
crash> list 0xffff8b4f8a213d18 -l dentry.d_sib -s dentry.__d_name.name,d_inode
ffff8b4f8a213d18
  __d_name.name = 0xffff8b4f8a213cb8 "link1.txt"
  d_inode = 0xffff8b4dc05582a0,
ffff8b514ffee818
  __d_name.name = 0xffff8b514ffee7b8 "tmp.txt"
  d_inode = 0x0,
ffff8b4dc693e2d8
  __d_name.name = 0xffff8b4dc693e278 "file.txt"
  d_inode = 0xffff8b4dc05582a0,
```

查看这`link1.txt`, `tmp.txt`  对应的upper(对应一个upper):
```
crash> ovl_inode.__upperdentry 0xffff8b4dc0558280
  __upperdentry = 0xffff8b4dcbefafc0,
  
crash> dentry.d_sb,__d_name.name 0xffff8b4dcbefafc0
  d_sb = 0xffff8b5d81810800,
  __d_name.name = 0xffff8b4dcbefaff8 "file.txt"
  
crash> super_block.s_type 0xffff8b5d81810800
  s_type = 0xffffffffc0750c20 <fuse_fs_type>,
```

> [!note] 可以看到`upper` 是一个fuse. 

## rename结束
```
crash> struct dentry.__d_name.name,d_parent ffff8b4dc693e240
  __d_name.name = 0xffff8b4dc693e278 "file.txt"
  d_parent = 0xffff8b4f43d3fbc0,
crash> struct dentry.__d_name.name,d_children 0xffff8b4f43d3fbc0
  __d_name.name = 0xffff8b4f43d3fbf8 "hardlink-test"
  d_children = {
    first = 0xffff8b510bdfe818
  },
crash> list 0xffff8b510bdfe818 -l dentry.d_sib -s dentry.d_inode,__d_name.name
ffff8b510bdfe818
  d_inode = 0x0,
  __d_name.name = 0xffff8b510bdfe7b8 "tmp.txt"
ffff8b514ffee818
  d_inode = 0xffff8b500cbaa5a0,
  __d_name.name = 0xffff8b514ffee7b8 "file.txt"
ffff8b4f8a213d18
  d_inode = 0xffff8b4dc05582a0,
  __d_name.name = 0xffff8b4f8a213cb8 "link1.txt"
```
同样，有两个文件`file.txt`, `link1.txt`, 看下他们的 `ovl_inode`

**file.txt**
```
crash> ovl_inode.__upperdentry 0xffff8b500cbaa580
  __upperdentry = 0xffff8b4dcbef9980,
crash> struct dentry.d_inode,__d_name.name,d_parent 0xffff8b4dcbef9980
  d_inode = 0xffff8b4e07734440,
  __d_name.name = 0xffff8b4dcbef99b8 "file.txt"
  d_parent = 0xffff8b4dcbefb680,
```

**link1.txt**
```
crash> ovl_inode.__upperdentry 0xffff8b4dc0558280
  __upperdentry = 0xffff8b4dcbefafc0,
  
crash> struct dentry.d_inode,__d_name.name,d_parent 0xffff8b4dcbefafc0
  d_inode = 0xffff8b4e076d5480,
  __d_name.name = 0xffff8b4dcbefaff8 "file.txt"
  d_parent = 0xffff8b4dcbefb680,
```

同样，两个文件仍然是同一个目录，遍历这个目录:
```
crash> struct dentry.__d_name.name,d_children 0xffff8b4dcbefb680
  __d_name.name = 0xffff8b4dcbefb6b8 "hardlink-test"
  d_children = {
    first = 0xffff8b4dcbef9a18
  },
crash> list 0xffff8b4dcbef9a18 -l dentry.d_sib -s dentry.d_inode,__d_name.name
ffff8b4dcbef9a18
  d_inode = 0xffff8b4e07734440,
  __d_name.name = 0xffff8b4dcbef99b8 "file.txt"
ffff8b4dcbefb958
  d_inode = 0xffff8b4e076d5480,
  __d_name.name = 0xffff8b4dcbefb8f8 "link1.txt"
ffff8b4dcbefb058
  d_inode = 0xffff8b4e076d5480,
  __d_name.name = 0xffff8b4dcbefaff8 "file.txt"
```

> [!danger] 和`ext4` 为upper做overlay，目录结构是一样的!


从upper看:
```
[root@A06-R08-I134-69-91TYB72 repro-run.LE3uqR]# ls backend/upper/root/hardlink-test/
file.txt  link1.txt
[root@A06-R08-I134-69-91TYB72 repro-run.LE3uqR]# cat backend/upper/root/hardlink-test/file.txt
new[root@A06-R08-I134-69-91TYB72 repro-run.LE3uqR]#
[root@A06-R08-I134-69-91TYB72 repro-run.LE3uqR]# cat backend/upper/root/hardlink-test/link1.txt
old[root@A06-R08-I134-69-91TYB72 repro-run.LE3uqR]#
```

也就是说最后一个 dentry ` d_inode = 0xffff8b4e076d5480, __d_name.name = 0xffff8b4dcbefaff8 "file.txt"` 是`unhash`的。

我们来确认下

## 确认 unhash 的 目录

> [!bug] 之前的环境已经没了，我重新复现了下

```
crash> struct dentry.__d_name.name,d_i_node ffff8b600f39b380
  __d_name.name = 0xffff8b600f39b3b8 "file.txt"
struct: invalid data structure reference: dentry.d_i_node
crash> struct dentry.__d_name.name,d_inode ffff8b600f39b380
  __d_name.name = 0xffff8b600f39b3b8 "file.txt"
  d_inode = 0xffff8b5e16da1ba0,
crash> ovl_inode.__upperdentry 0xffff8b5e16da1b80
  __upperdentry = 0xffff8b5f852c4cc0,
crash> dentry.__d_name.name,d_parent 0xffff8b5f852c4cc0
  __d_name.name = 0xffff8b5f852c4cf8 "file.txt"
  d_parent = 0xffff8b6097aca3c0,
  
crash> dentry.__d_name.name,d_children 0xffff8b6097aca3c0
  __d_name.name = 0xffff8b6097aca3f8 "hardlink-test"
  d_children = {
    first = 0xffff8b5f852c4d58
  },
crash> list 0xffff8b5f852c4d58 -l dentry.d_sib -s dentry.__d_name.name,d_inode
ffff8b5f852c4d58
  __d_name.name = 0xffff8b5f852c4cf8 "file.txt"
  d_inode = 0xffff8b605478c100,
ffff8b5f851bbd18
  __d_name.name = 0xffff8b5f851bbcb8 "link1.txt"
  d_inode = 0xffff8b605478d7c0,
ffff8b6097acab18
  __d_name.name = 0xffff8b6097acaab8 "file.txt"
  d_inode = 0xffff8b605478d7c0,
```

> [!notion] 我们期望最后一个file.txt是`unhash`

我们来看下 :
```
crash> list 0xffff8b5f852c4d58 -l dentry.d_sib -s dentry.__d_name.name,d_inode,d_hash
ffff8b5f852c4d58
  __d_name.name = 0xffff8b5f852c4cf8 "file.txt"
  d_inode = 0xffff8b605478c100,
  d_hash = {
    next = 0x0,
    pprev = 0xffffcc35c2d6c808
  },
ffff8b5f851bbd18
  __d_name.name = 0xffff8b5f851bbcb8 "link1.txt"
  d_inode = 0xffff8b605478d7c0,
  d_hash = {
    next = 0x0,
    pprev = 0xffffcc35c1d86478
  },
ffff8b6097acab18
  __d_name.name = 0xffff8b6097acaab8 "file.txt"
  d_inode = 0xffff8b605478d7c0,
  d_hash = {
    next = 0x0,
    pprev = 0x0
  },
```

> [!success] 果然最后一个是unhash
> PS： 内核判断是否是unhash的代码为:
> ```cpp
> static inline bool  hlist_bl_unhashed(const struct hlist_bl_node *h)
> {
> 	return !h->pprev;
> }
> 
> static inline int d_unhashed(const struct dentry *dentry)
> {
> 	return hlist_bl_unhashed(&dentry->d_hash);
> }
> 
> ```

> [!summary] 那也就是说，无论是`ext4`, 还是 `fuse` 作为upper, 都会导致 overlay 中 `link1.txt` 指向unhash的 `upper/file.txt`。但是似乎在后面的流程中出现了异常。


# 继续调试后面流程

为了简化调试，我们直接进入`hardlink-test`目录，直接`ls link1.txt`
```sh
[root@A06-R08-I134-69-91TYB72 ~]# cd /root/wfq/repro-run.fDdDU5/merged/root/hardlink-test/
[root@A06-R08-I134-69-91TYB72 hardlink-test]# ls link1.txt
ls: cannot access 'link1.txt': Stale file handle
```

通过`strace` 调试，发现是`statx`报错:
```
statx(AT_FDCWD, "link1.txt", AT_STATX_SYNC_AS_STAT|AT_NO_AUTOMOUNT, STATX_MODE, 0x7ffecb0cc500) = -1 ESTALE (Stale file handle)
```
我们用`function graph tracer` 抓去 `do_statx`的调用栈, 大概的流程是:
```cpp
do_statx
=> vfs_statx
   => filename_lookup()
      # 这个会尝试调用两次，采用不同flags, 两次都返回ESTALE
      => path_lookup()
         => link_path_walk()
         # 从dcache中优先查找
         => lookup_fast()
            => do_revalidate()
               => dentry->d_op->d_revalidate
                  => ovl_dentry_revalidate
                  
ovl_dentry_revalidate
=> ovl_dentry_revalidate_common
   # 尝试找upper
   => upper = ovl_i_dentry_upper(inode);
      => ovl_revalidate_real(upper, flags, weak)
         => if (d->d_flags & DCACHE_OP_REVALIDATE)
            # dir 是 hardlink-test
            # d 其实是那个unhash的 file.txt dentry
            # n.name 待调试
            => d->d_op->d_revalidate(dir, &n.name, d, flags)
               => fuse_dentry_revalidate()
```

好，我们先看到这里。 使用`bpftrace`([链接](https://github.com/cai-fuqiang/md/blob/master/case/overlay_upper_fuse_link_ESTALE/v1))调试下(将输出格式手动美化下)
```sh
do_statx name link1.txt
  path_lookupat flags=257 name= pathname(link1.txt)
    lookup_fast dentry hardlink-test
      ovl_dentry_revalidate name(link1.txt) dentry_name(link1.txt) flags(257)
        ovl_revalidate_real dentry_name(file.txt) d_flags(2097412) pflags(257) weak(0) hash_pprev(0)
          fuse_dentry_revalidate name(file.txt) dentry_name(file.txt) flags(257) return(-10)
        ovl_revalidate_real retval(-10)
      ovl_dentry_revalidate retval(-10)
      ovl_dentry_revalidate name(link1.txt) dentry_name(link1.txt) flags(1)
        ovl_revalidate_real dentry_name(file.txt) d_flags(2097412) pflags(1) weak(0) hash_pprev(0)
          fuse_dentry_revalidate name(file.txt) dentry_name(file.txt) flags(1) return(0)
        ovl_revalidate_real retval(-116)
      ovl_dentry_revalidate retval(-116)
  path_lookupat retval -116
  path_lookupat flags=129 name= pathname(link1.txt)
    lookup_fast dentry hardlink-test
      ovl_dentry_revalidate name(link1.txt) dentry_name(link1.txt) flags(129)
        ovl_revalidate_real dentry_name(file.txt) d_flags(2097412) pflags(129) weak(0) hash_pprev(0)
          fuse_dentry_revalidate name(file.txt) dentry_name(file.txt) flags(129) return(0)
        ovl_revalidate_real retval(-116)
      ovl_dentry_revalidate retval(-116)
  path_lookupat retval -116
do_statx return -116
```

有几点可以重点关注 :
1. `path_lookupat()`尝试调用了两次。
2. 虽然`ovl_dentry_revalidate()` 要验证的`dentry` 是 `link1.txt`, 但是由于 `overlay`的机制, `upper` 指向`unhash`的 `file.txt dentry`。
3. 第一次`path_lookupat()` 的`lookup_fast()` 尝试调用了两次 `ovl_revalidate_revalidate()->ovl_revalidate_real()`, 第二次调用`ovl_revalidate_real()`时，即便是`fuse_dentry_revalidate()`即便是返回0, `ovl_revalidate_real()`也会返回失败
4. 第二次调用`path_lookupat()->lookup_fast()->ovl_dentry_revalidate()->ovl_revalidate_real()` 现象和上面一样。

我们先从`ovl_revalidate_real()`出发看看代码:
```cpp
ovl_revalidate_real
# 咱们不走这个分支，暂不关注
=> if (weak) ...
# 上面调试 d->d_flags为 2097412 ,
# DCACHE_OP_REVALIDATE是 bit(2),
# 有这个flags
-- else if (d->d_flags & DCACHE_OP_REVALIDATE)
   => parent = get d parent
   # 我理解是，在dentry.__d_name.name 借用name到n中
   => take_dentry_name_snapshot(&n, d)
   => ret = d->d_op->d_revalidate(dir, &n.name, d, flags)
   => if (!(flags & LOOKUP_RCU)) 
      => dput(parent)
   # 如果是0，也做相关检查
   => if (!ret)
      => if (!(flags & LOOKUP_RCU))
         # 将其unhash
         => d_invalidate(d)
      => ret = -ESTALE
=> return ret
```

> [!note] `d_op->d_revalidate()` 返回值 如果是0， 还是负数都会返回错误，只有返回 `=1`才表示正确。

> [!todo]  所以，接下来要调试下 `fuse_dentry_revalidate` 具体流程。

***

修改`bpftrace`脚本 ([链接](https://github.com/cai-fuqiang/md/tree/master/case/overlay_upper_fuse_link_ESTALE/v2)) 用来调试`fuse_dentry_revalidate()` 部分:

得到输出为:
```
do_statx name link1.txt
  path_lookupat flags=257 name= pathname(link1.txt)
  loopup_fast dentry hardlink-test
    ovl_dentry_revalidate name(link1.txt) dentry_name(link1.txt) flags(257)
      ovl_revalidate_real dentry_name(file.txt) d_flags(2097412) pflags(257) weak(0) hash_pprev(0)
        fuse_dentry_revalidate dentry(ffff8b5f22e6acc0) name(file.txt) dentry_name(file.txt) flags(257)
        fuse_dentry_revalidate nodeid(7f12c8001210) state(2) inode(ffff8b5ea10b3dc0)
        fuse_dentry_revalidate fuse dentry time 0, jiffies(4456440206)
        fuse_dentry_revalidate return(-10)
      ovl_revalidate_real retval(-10)
    ovl_dentry_revalidate retval(-10)
    ovl_dentry_revalidate name(link1.txt) dentry_name(link1.txt) flags(1)
      ovl_revalidate_real dentry_name(file.txt) d_flags(2097412) pflags(1) weak(0) hash_pprev(0)
        fuse_dentry_revalidate dentry(ffff8b5f22e6acc0) name(file.txt) dentry_name(file.txt) flags(1)
        fuse_dentry_revalidate nodeid(7f12c8001210) state(2) inode(ffff8b5ea10b3dc0)
        fuse_dentry_revalidate fuse dentry time 0, jiffies(4456440206)
          fuse_simple_request ret = 0
          fuse_chan_queue_forget fuse_args->nodeid(7f12c80011d0) fuse_entry_out->nodeid(7f12c0001380)
        fuse_dentry_revalidate return(0)
      ovl_revalidate_real retval(-116)
    ovl_dentry_revalidate retval(-116)
  path_lookupat retval -116
  path_lookupat flags=129 name= pathname(link1.txt)
    loopup_fast dentry hardlink-test
      ovl_dentry_revalidate name(link1.txt) dentry_name(link1.txt) flags(129)
        ovl_revalidate_real dentry_name(file.txt) d_flags(2097412) pflags(129) weak(0) hash_pprev(0)
          fuse_dentry_revalidate dentry(ffff8b5f22e6acc0) name(file.txt) dentry_name(file.txt) flags(129)
          fuse_dentry_revalidate nodeid(7f12c8001210) state(2) inode(ffff8b5ea10b3dc0)
          fuse_dentry_revalidate fuse dentry time 0, jiffies(4456440206)
            fuse_simple_request ret = 0
            fuse_chan_queue_forget fuse_args->nodeid(7f12c80011d0) fuse_entry_out->nodeid(7f12c0001380)
          fuse_dentry_revalidate return(0)
        ovl_revalidate_real retval(-116)
      ovl_dentry_revalidate retval(-116)
  path_lookupat retval -116
do_statx return -116
```

* 首先`fuse_dentry->time` 为0 ，肯定比当前 `jitties` 小, 所以要走`fuse lookup`, 请求`fuse server`
* **请求返回后,  `fuse_dentry`  返回的 nodeid(`7f12c0001380`) 和原来 `file.txt` 的 nodeid(`7f12c8001210`) 不同 !**

> [!notion] 我这边强烈怀疑 返回的 `nodeid` 是，hashed 的file.txt 的nodeid， 我们验证下

***

> [!failure] 之前的环境又没了，我们重新复现下.

```
crash> struct dentry.__d_name.name,d_inode ffff8b5e146e72c0
  __d_name.name = 0xffff8b5e146e72f8 "file.txt"
  d_inode = 0xffff8b600f328ca0,
crash> struct ovl_inode.__upperdentry 0xffff8b600f328c80
  __upperdentry = 0xffff8b5f9c245e00,
crash> struct dentry.__d_name.name,d_parent 0xffff8b5f9c245e00
  __d_name.name = 0xffff8b5f9c245e38 "file.txt"
  d_parent = 0xffff8b5f9c245b00,
crash> struct dentry.__d_name.name,d_children 0xffff8b5f9c245b00
  __d_name.name = 0xffff8b5f9c245b38 "hardlink-test"
  d_children = {
    first = 0xffff8b5f9c245e98
  },
crash> list 0xffff8b5f9c245e98 -l dentry.d_sib -s dentry.__d_name.name,d_inode
ffff8b5f9c245e98
  __d_name.name = 0xffff8b5f9c245e38 "file.txt"
  d_inode = 0xffff8b5ea1387840,
ffff8b5f22e6a518
  __d_name.name = 0xffff8b5f22e6a4b8 "link1.txt"
  d_inode = 0xffff8b5ea1382700,
ffff8b6097acdad8
  __d_name.name = 0xffff8b6097acda78 "file.txt"
  d_inode = 0xffff8b5ea1382700,
```

好，我们来看下，这些`inode`的`nodeid`
```
crash> struct fuse_inode.nodeid 0xffff8b5ea1387840 -x
  nodeid = 0x7f57c0009360,
crash> struct fuse_inode.nodeid 0xffff8b5ea1382700 -x
  nodeid = 0x7f57b80011f0,
crash> struct fuse_inode.nodeid 0xffff8b5ea1382700 -x
  nodeid = 0x7f57b80011f0,
```

> [!note] `fuse_args->nodeid` 是 `dir`( 父目录的`nodeid`),  这个`LOOKUP fuse request` 是想让fuse server根据`dir nodeid` + `name("file.txt")` 获取 `"file.txt"`文件的nodeid，然后再由后面流程比对。

在重新执行bpftrace，获取nodeid
```
fuse_dentry_revalidate nodeid(7f57b80011f0) state(0) inode(ffff8b5ea1382700)
                       ^^^^^^^^^^^^^^^^^^^^
fuse_chan_queue_forget fuse_args->nodeid(7f57b80011b0) fuse_entry_out->nodeid(7f57c0009360)
                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

> [!check] 我们也可以在检查下`dir nodeid`
> ```
> crash> struct dentry.d_inode,__d_name.name 0xffff8b5f9c245b00
>   d_inode = 0xffff8b5d81c8de40,
>   __d_name.name = 0xffff8b5f9c245b38 "hardlink-test"
> crash> struct fuse_inode.nodeid 0xffff8b5d81c8de40 -x
>   nodeid = 0x7f57b80011b0,
> ```
> 
> 符合预期✅

我们可以得出结论了!

# 总结

> [!summary] 该问题,  是由于 `overlay rename` 的机制导致,  `rename`时，当 dest 为有硬链接映射文件(例子中的 `file.txt`, `link1.txt`，并且dest在的`overlay` 的`ovl_inode` 所在的dentry的文件名和当前rename dest 文件名相同(`file.txt`)`。这时，overlay` 中的被rename的 overlay inode(`file.txt`)会解除对 原有 `ovl_inode`的占用。硬链接 的另一个文件(`link.txt`)。还仍然占用。但是该文件在upper层已经被`unhash`

> [!summary] 当我们再次调用`lookup`, 另一个硬链接文件时(`link1.txt`),  在 `revalidate` 时，由于 该`overlay inode` 指向的是 `upper` 的 `dentry`(`unhash` 的 `file.txt`) 会走`fuse_dentry_revalidate()`, 该函数会发出 `LOOKUP file.txt` 的fuse请求，并校验原来fuse inode cache 中的`nodeid`和请求从后端获得的`nodeid`是否相同，**而server 看到的file.txt 是 hashed 的file.txt， 所以返回的nodeid和原来的不同!, 所以报 `ESTALE`错误**


> [!question] 
> Q: 那究竟是哪个组件的问题呢？
> A: 我个人认为还是`overlay`的问题。他为了rename hard link file 方便，不去操作同`inode`的其他`hard link file` 的`ovl_inode`。让其指向了一个`unhash` 的 `upper entry`, 而在 `revalidate` 时，又没有做特殊处理。而`fuse`这边，upper 的文件没毛病，而 `LOOKUP`的逻辑也没啥 问题。所以来看，是overlay 的不合理处理导致。

> [!faq]
> Q: 那为什么`ext4`没有问题呢?
> A: `ext4` 作为本地文件系统，不用`revalidate`.