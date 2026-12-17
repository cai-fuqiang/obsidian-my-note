---
share_link: https://39.107.100.184:3001/q6kjn3bo#FThyr8K1yloILA6KJRiGtw
share_updated: 2026-12-17T22:44:03+08:00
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