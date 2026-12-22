---
share_link: https://39.107.100.184:3001/t7exxk6f#blu/wR0I1dQuM0CZOgl4NQ
share_updated: 2026-12-22T09:49:12+08:00
---
# 数据结构
## enum dentry_flags

| value                 | 作用                                       |
| --------------------- | ---------------------------------------- |
| `DCACHE_DISCONNECTED` | `VFS 允许在不知道文件路径的情况下，先根据 inode 建立 dentry` |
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
| p1     | dentry * | child dentry                                                                                                            |
| p2     | dentry * | ancestor dentry                                                                                                         |
| retval | dentry * | 假如`p2`是`p1`的祖先，返回整个链路上的`p2` child <br><br>e.g.<br><br>`p1 = a; p2 = b`<br>`p1->parent = p3; p3->parent = p1`<br><br>则返回 |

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