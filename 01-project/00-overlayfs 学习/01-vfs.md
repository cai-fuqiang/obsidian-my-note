---
share_link: https://39.107.100.184:3001/t7exxk6f#blu/wR0I1dQuM0CZOgl4NQ
share_updated: 2026-12-22T09:49:12+08:00
---
# 数据结构
## enum dentry_flags

| value                 | 作用                                       |
| --------------------- | ---------------------------------------- |
| `DCACHE_DISCONNECTED` | `VFS 允许在不知道文件路径的情况下，先根据 inode 建立 dentry` |
| `DCACHE_PAR_LOOKUP`   | ``                                       |
# API
## d_revalidate

用于验证在从`dcache` 中获取一个缓存时，验证其是否有效。

## do_move

| 参数     | 类型       | 作用               |
| ------ | -------- | ---------------- |
| dentry | dentry * | source  `dentry` |
| target | dentry * | dest dentry      |
> [!note] 其他说明

```cpp
do_move
=> write_seqlock(&rename_lock)
=> __do_move(dentry, target, false)
=> write_sequnlock(&rename_lock)
```

`__do_move` 参数说明:

| 参数       | 类型       | 作用         |
| -------- | -------- | ---------- |
| dentry   | dentry * | 同 do_move  |
| target   | ^        | ^          |
| exchange | bool     | 表示是交换，还是覆盖 |



<!-- code-outline format=1 -->
- [d_move()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3339-L3354) 将dentry move 到 target <!-- co-style default square-function --> ^co-1729289834a5
  - [L3344](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3344) 💬 最终会更新dcache
  - [__d_move()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3351) <!-- co-type call --> [[#^co-3c0d874d593d|函数定义]] ^co-4f5322800e19
    - [__d_move()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3254-L3337) ^co-3c0d874d593d
      <!-- co-detail -->
      <!-- co-access https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Flinux%2Fblob%2Fd74658b96e25068f71203c4be3d2c2c827f8b10c%2Ffs%2Fdcache.c dentry.d_seq --> L3291 写入 `dentry` [[Code/linux/include/linux/dcache.h#^co-b85bf6bf80dc84a9|dentry.d_seq]] · 在`__d_move()` 时
      <!-- /co-detail -->
      - [WARN_ON(!dentry->d_inode);](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3261) 源不能是Negative dcache; 见 `do_move()`函数注释 <!-- co-style red layers --> <!-- co-type block --> ^co-b2fdced765b6
      - [if (WARN_ON(dentry == target))](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3262-L3263) 如果 dentry == target 则不需要在处理 <!-- co-type block --> ^co-7336fbf286e4
      - [BUG_ON(d_ancestor(target, dentry));](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3265) 目的不能是源的祖先; 由调用者保证 <!-- co-style default layers --> <!-- co-type block --> ^co-3dd5df07ebdd
        <!-- co-detail -->
        例如有如下tree
        ```
        dir1/dir2/a.txt
        dir1/dir2/dir3/b.txt
        ```

        此时如果我们执行 `move dir3 dir2`
        <!-- /co-detail -->
      - [lock target/dentry 's d_parent.d_lock](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3266-L3283) 判断需要对哪些dentry加锁，包括源目的dentry，以及其parent <!-- co-style default layers --> <!-- co-type block --> ^co-404df58a7a18
        - [p = d_ancestor(old_parent, target);](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3267) old_parent 是否是target祖先 <!-- co-style default layers --> <!-- co-type block --> ^co-fd6a3b923cdc
        - [if (IS_ROOT(dentry))](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3268-L3270) 如果 `dentry`(源)是`root`，说明源是目的祖先，则报`BUG()`, 否则仅仅对目标的 d->parent 加锁 <!-- co-type flow --> ^co-7fdc95f9e428
          <!-- co-detail -->
          有两点需要说明:
          1.  `dentry` 如果是root，则说明`dentry->parent == dentry`, 则源是目的祖先
          2.  如果源不是目的祖先，因为`dentry` 没有 `parent`(或者说parent 是他自己), 则不需要对源parent 加锁，只需要对目的加锁
          <!-- /co-detail -->
        - [old_parent = dentry->d_parent;](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3266) old parent 赋值为 源的 父目录 <!-- co-type block --> ^co-e8f38031ce12
        - [else if (!p)](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3271-L3274) 如果源不是root，并且源的parent不是目的的祖先，则需要对两者的parent加锁 <!-- co-type flow --> ^co-3823a65220f6
        - [else](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3275-L3281) 源不是root，但是源的parent是目的的祖先，情况比较复杂，见详情 <!-- co-style red git-branch --> <!-- co-type flow --> <!-- co-status done --> ^co-4bd60498d6c1
          <!-- co-detail -->
          走到这里说明 `dentry` 不是`root`，而 `dentry->parent` 是目的的祖先,  而`p`表示整个链路上的 dentry->parent的child


          <!-- /co-detail -->
          - [L3276](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3276) 💬 如果 p == dentry , 说明 dentry也在整个链路上，是target 的祖先。所以需要报告BUG
          - [L3277](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3277) 💬 要移动dentry，先给dentry->parent 加锁
          - [if (p != target)](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3278-L3280) p != target 表示 target的parent 不是 dentry->parent <!-- co-type flow --> ^co-b59d31d2e4df
            - [L3279](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3279) 💬 否则两者的 parent一样，上面加了一次锁，这里就不用加了，否则还得再加一次
        - [lock(dentry,target ->d_lock)](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3282-L3283) 对源，目的dentry本身加锁 <!-- co-type block --> ^co-a885f622c236
        - [if d_in_lookup(target)](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3285-L3289) 如果target 处于正在查找的状态 <!-- co-type block --> ^co-10350d0bab17

```cpp
__do_move
# !dentry->d_inode 表示 Negative dcache, 
=> WARN_ON(!dentry->d_inode)
# 目标和源相同
=> if (WARN_ON(dentry == target))
   \> return
# 目的是源的祖先
=> BUG_ON(d_ancestor(target, dentry))
# 源的parent 看看是不是目的的祖先
=> old_parent = dentry->d_parent
   p = d_ancestor(old_parent, target)

# 如果源是root
=> if (IS_ROOT(dentry))
   # 并且 target 是源的一个子目录, 这种是不允许的, 见图示1右边
   \> BUG_ON(p);
   # 走到这里说明，源是root，并且不是target的祖先
   # 对目的的parent上锁
   => spin_lock(&target->d_parent->d_lock);
# 源不是root, 并且源的parent不是target的祖先。
=> else if(!p)
   \> spin_lock(&target->d_parent->d_lock)
      spin_lock_nested(&old->parent->d_lock, DENTRY_D_LOCK_NESTED);
# 源不是root，并且源的parent是target的祖先
=> else
   # dentry是target的祖先
   \> BUG_ON(p == dentry)
   # 说明 dentry 不是target祖先
   spin_lock(&old_parent->d_lock())
   # target->parent 不是 dentry->parent
   => if (p != target)
      # 这样的情况下，需要对target->d_parent 也加锁。
      \> spin_lock_nested(&target->d_parent->d_lock, DENTRY_D_LOCK_NESTED)
# dentry，target 都加锁
=> spin_lock_nested(&dentry->d_lock, 2);
=> spin_lock_nested(&target->d_lock, 3);
=> if (unlikely(d_in_lookup(target)))
   => TODO
# seq write lock both
=> write_seqcount_begin(&dentry->d_seq)
=> write_seqcount_begin_nested(&target->d_seq, DENTRY_D_LOCK_NESTED)

###############
# unhash both #
###############
=> if (!d_unhashed(dentry))
   \> __d_drop(dentry)
   
=> if (!d_unhashed(target))
   \> __d_drop(target)
  
# 切换dentry->parent 为 target->d_parent 
=> dentry->d_parent = target->d_parent;
# 不是交换的情况下, 即覆盖, 覆盖的情况下，target最终是要被删除的 
=> if (!exchange)
   # 将target name, copy到 源
   => copy_name(dentry, target)
   # 前面只是将target->d_hash 从hash表中删除了，没有清value
   # 这里给清成 NULL
   => target->d_hash.pprev = NULL;
# 下面是交换的情况下, 交换的情况下，相当于两者位置互换(名字也互换)
-- else
   # 也需要将target parent 设置到源
   => target->d_parent = old_parent
   => swap_names(dentry, target)
   # 将 target 从 parent->d_children 链上删除
   => if (!hlist_unhashed(&target->d_sib))
      \> __hlist_del(&target->d_sib)
    # 前面已经更换了 target->d_parent; 该操作再将 target->d_sib, 
    # 连接到新的 parent->d_children上
    => hlist_add_head(&target->d_sib, &target->d_parent->d_children)
    # 将target再次放到全局的hash表
    => __d_rehash(target)
    # TODO
    => fsnotify_update_flags(target)
# 解锁 xxx->d_seq
=> write_seqcount_end(&target->d_seq);
=> write_seqcount_end(&dentry->d_seq);

=> if (dir)
   => TODO
# 现在的和之前的不相等，说明向目的 parent 做了add操作，前面加过锁
=> if (dentry->d_parent != old_parent)
   => spin_unlock(&dentry->d_parent->d_lock);
# dentry 不是root，则需要在old_parent上删除, 所以前面也加了锁。
=> if (dentry != old_parent)
   => spin_unlock(&old_parent->d_lock);
```

***
**图示1**: `dentry->parent`  是`target`祖先 && 源本身是root，并且是target祖先

```mermaid
---
config:
  theme: default
---
flowchart TD
    A["dentry->parent"]
    B["dentry"]
    step_3["a"]
    step_4["b"]
    step_5["target"]
    step_6["dentry = root;dentry->parent=dentry"]
    step_7["a"]
    step_8["target"]

    A --> B
    A --> step_3
    step_3 --> step_4
    step_4 --> step_5
    B -.->|move| step_5
    step_6 --> step_7
    step_7 --> step_8
    step_6 -.->|move->BUG| step_8

    style step_6 fill:#d1fae5,stroke:#059669,color:#065f46

    linkStyle 7 stroke:#e11d48
```


## d_ancestor

**作用**: 查看 `p1` 是否是`p2`的祖先

| 参数     | 类型       | 作用                                                                                                                      |
| ------ | -------- | ----------------------------------------------------------------------------------------------------------------------- |
| p1     | dentry * | ancestor dentry                                                                                                         |
| p2     | dentry * | child dentry                                                                                                            |
| retval | dentry * | 假如`p1`是`p2`的祖先，返回整个链路上的`p1` child <br><br>e.g.<br><br>`p1 = a; p2 = b`<br>`p1->parent = p3; p3->parent = p1`<br><br>则返回 |

## d_alloc_parallel

- [d_alloc_parallel()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3009-L3035) <!-- co-type function --> <!-- co-group co-a714f5ce3ebe2ded --> ^co-11954677d63d
  - [L3015](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3015) 💬 不仅要创建文件，还要 1. 保证其实唯一的，并
  - [__d_alloc_parallel()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3034) <!-- co-type call --> [[#^co-34801a36d5d3|函数定义]] ^co-e3af811616c1
    - [__d_alloc_parallel()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L2892-L3007) <!-- co-type function --> ^co-34801a36d5d3

## d_instantiate

```cpp
d_instantiate
=> __d_instantiate
   # 此时还未hash 不能应该能LOOKUP到
   => WARN_ON(d_in_lookup(dentry))
   #  将dentry 链入 inode->i_dentry
   => hlist_add_head(&dentry->d_alias, &inode->i_dentry)
   # #TODO
   =>  raw_write_seqcount_begin(&dentry->d_seq);
	   __d_set_inode_and_type(dentry, inode, add_flags);
	   raw_write_seqcount_end(&dentry->d_seq);
	   fsnotify_update_flags(dentry);
```


## rename

### struct renamedata

例如:
```
mkdir dir_source dir_dest
touch dir_source/file_source
touch dir_dest/file_dest
mv  dir_source/file_source  dir_dest/file_dest
```

| 成员              | 类型                | 作用                                 | detail/示例                      |
| --------------- | ----------------- | ---------------------------------- | ------------------------------ |
| mnt_idmap       | mnt_idmap *       | 当前挂载点的 UID/GID <br>映射关系，用于权限检查     | 所在 mount 的 idmap               |
| old_parent      | dentry *          | source 的目录                         | dentry(dir_source)             |
| old_dentry      | dentry *          | source 文件本身                        | dentry(dir_source/file_source) |
| new_parent      | dentry *          | dest 的目录                           | dentry(dir_dest)<br>           |
| new_dentry      | dentry *          | dest 文件本身                          | dentry(dir_dest/file_dest)     |
| delegated_inode | delegated_inode * | 用于返回需要解除<br>`delegation`的inode<br> | 和 xfs  相关<br>                  |
| flags           | int               | 控制rename的具体行为                      | e.g. `RENAME_EXCHANGE`         |
### vfs_rename
```cpp
vfs_rename
=> 局部变量赋值 {
     old_dir::inode = d_inode(rd->old_parent)
     new_dir::inode = d_inode(rd->new_parent)
     old_dentry::dentry = rd->old_dentry
     new_dentry::dentry = rd->new_dentry
     source::inode = old_dentry->d_inode
     target::inode = new_dentry->d_inode
     # source file 是否是目录 
     is_dir = d_is_dir(old_entry)
   }
# 检查是否允许移除 source file dentry
=> may_delete_dentry(, old_dir, old_entry, is_dir)
=> if (!target)
   # dest inode没有, 说明在rename之前，没有dest path 没有文件
   # 检查创建权限
   \> may_create_dentry(, new_dir, new_dentry,)
-- else
   # 这种情况下，需要检查目标目录是否能移除
   => new_is_dir = d_is_dir(new_dentry)
   \> if (!(flags & RENAME_EXCHANGE))
      \> may_delete_dentry(, new_dir, new_dentry, is_dir)
   -- else
      \> may_delete_dentry(, new_dir, new_dentry, new_is_dir)
...
=> old_dir->i_op->rename(,old_dir, old_dentry, new_dir, new_dentry,)
   => ovl_rename
...
```

# 附录

## A.1 Negative && Positive dcache 
* Positive: 关联了有效的 `inode`, 代表一个真实存在的文件/目录
* Negative dentry: 不关联任何`inode`, (`dentry->d_inode`是 NULL),  代表内核已知某个name 在当前目录下不存在

`Postive dcache` 可以简单认为我们可以通过ls看到的dcache，而`Negative dentry` 的作用是什么:

> [!faq] Negative dcache 作用
> **==加速=="文件==不存在==的查找"**

## A.2 OverlayFS NFS Export Support


## A.3 d_revalidate && d_weak_revalidate

|特性|`d_revalidate`|`d_weak_revalidate`|
|---|---|---|
|触发场景|正常路径 lookup 命中 dcache|路径跳转后结束 path walk|
|主要检查|文件名、父目录与 inode 的关联是否有效|目标 inode 是否仍然有效|
|对应标志|`DCACHE_OP_REVALIDATE`|`DCACHE_OP_WEAK_REVALIDATE`|
|主要调用位置|`lookup_fast()` 等|`complete_walk()`|
|支持 RCU-walk|是|否|
|中间路径组件|可以调用|不在每个中间组件调用|