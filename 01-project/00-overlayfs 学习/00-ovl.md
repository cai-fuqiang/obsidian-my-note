# 数据结构
## struct ovl_fs_context

| 成员           | 类型                   | 作用                        |
| ------------ | -------------------- | ------------------------- |
| upper        | path                 | 记录 upper 路径               |
| work         | path                 | 记录work 路径                 |
| capacity     | path                 | `lower` 数组当前分配的容量         |
| nr           | size_t               |                           |
| set          | ovl_opt_set          | 由用户显示指定的挂载选项              |
| lower        | ovl_fs_context_layer | 用户通过 `lowerdir=` 传入的完整字符串 |
| casefold_set | bool                 |                           |
## struct ovl_fs_context_layer

| 成员   | 类型       | 作用             |
| ---- | -------- | -------------- |
| name | `char *` | lower层的路径名称字符串 |
| path | path     | lower层的路径      |

## struct ovl_inode_params

| 成员                 | 类型        | 作用        |
| ------------------ | --------- | --------- |
| newinode           | inode     | 要操作的inode |
| upperdentry        | dentry    |           |
| oe                 | ovl_entry |           |
| index              | bool      |           |
| redirect           | char *    |           |
| lowerdata_redirect | char *    |           |

## struct ovl_inode
| 成员                 | 类型            | 作用                          |
| ------------------ | ------------- | --------------------------- |
| cache              | ovl_dir_cache | 缓存合并后的目录项                   |
| lowerdata_redirect | char *        | 保存普通文件真实数据所在的重定向路径，供延迟查找使用  |
| redirect           | char *        | 保存upper重定向 路径               |
| version            | u64           |                             |
| flags              | unsigned long |                             |
| vfs_inode          | inode         | vfs 通用inode 数据              |
| `__upperdentry`    | dentry *      | 如果文件存在upper，则指向upper dentry |
| `oe`               | ovl_entry     | 存储lower dentry相关信息          |
## struct ovl_entry

| 成员             | 类型           | 作用                |
| -------------- | ------------ | ----------------- |
| `__numlower`   | unsigned int | 标记lower层数         |
| `__lowerstack` | `ovl_path[]` | 记录 每个lower层的 path |

## struct ovl_path

| 成员        | 类型          | 作用                    |
| --------- | ----------- | --------------------- |
| ovl_layer | ovl_layer * | 描述lower layer（这一层的信息) |
| dentry    | dentry *    | 描述`lower dentry`      |

## struct ovl_file
| 成员        | 类型     | 作用                                                                       |
| --------- | ------ | ------------------------------------------------------------------------ |
| realfile  | file * | `open()`时打开的真实文件，可能是lower 可能是upper                                       |
| upperfile | file * | `open()`时打开的是lower，而后面有人更新了，这时，copyup到upper。再次访问，就会将 upperfile 更新到upper。 |

## enum ovl_path_type

| value              | 作用                        |
| ------------------ | ------------------------- |
| `__OVL_PATH_UPPER` | 只要存在 upper dentry，就设置该标志。 |
| `__OVL_PATH_MERGE` |                           |
| `OVL_PATH_ORIGIN`  |                           |
## enum ovl_entry_flag

| value               | 作用                                                                                                                                                                                                                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `OVL_E_UPPER_ALIAS` | 表示**当前 overlay dentry 对应的文件名，在 upper 层已经存在==实际的目录项==（alias）。**                                                                                                                                                                                                                       |
| `OVL_E_OPAQUE`      | Opaque 时不透明的意思，<br><br>这个选项只针对dir，如果设置了该选项，则阻止 lower  参与overlayfs 路径合并，例如:<br><br>upper:<br>opaque_dir/a<br><br>lower:<br>opaque_dir/b; opaque_dir/c<br><br>merge:<br>opaque_dir/a(而非 opaque_dir/a;opeque_dir/b;opeque_dir/c)<br><br>而whiteout要置位该bit的同时，还要将 `dentry->inode`写成 NULL。 |


# 流程

## ovl_open
```cpp
ovl_open
# 和lazy lookup 相关，暂时不看
=> ovl_verify_lowerdata
=> ovl_maybe_copy_up
   => if (!ovl_open_need_copy_up(dentry, flags))
        => if (ovl_already_copied_up(dentry, flags))
           \> return false
        => if (special_file(d_inode(dentry)->i_mode))
           \> return false
        => if (!ovl_open_flags_need_copy_up(flags)) 
              => if (!flags) return false;
              # write 和 O_TRUNC 都意味着要写
	          => return (OPEN_FMODE(flags) & FMODE_WRITE) 
	                  || (flags & O_TRUNC)
           \> return flase
       # if (!ovl_open_need_copy_up())
       \> return false
    # 走到这里说明需要copy up
    => return ovl_copy_up_flags()
=> ovl_path_realdata
   => 
=> ovl_open_realfile
=> of = ovl_file_alloc(realfile)l
=> file->private_data = of
```

`ovl_copy_up_flags()`
```cpp
ovl_copy_up_flags
# 获取 path_type
=> type = ovl_path_type(dentry)
   => if (ovl_dentry_upper(dentry))
```

## ovl_rename
```cpp
ovl_rename
=> ovlrd::ovl_renamedata = ovlrd = 
   {
      .overwrite = !(flags & REMOVE_EXCHANGE);
   };
=> ovl_rename_start(&ovlrd, &list);
=> ovl_rename_end();
=> with_ovl_creds(old->d_sb)
   => ovl_rename_upper()
=> dput(ovl_cache)
```

ovl_rename_start
```cpp
ovl_rename_start
# 说明需要覆盖，也就是需要用old覆盖new
=> if (ovlrd->overwrite)
   # 判断old dentry，是否在lower中有。如果有可能需要创建 whiteout
   => if (ovl_lower_positive(old))
      # 判断new dentry 是否已经是一个whiteout, 
      => if (!ovl_dentry_is_whiteout(new))
         # 如果不是writeout，则将 原来的upper 文件rename成一个writeout
         \> ovlrd->flags |= RENAME_WRITEOUT
      -- else
         # 如果是writeout，则将new 和 old 交换即可
         # rename之前 upper
         #    [new dentry]: whiteout [old dentry]: a
         # rename之后 upper
         #    [new dentry]: old的内容 [old dentry]: whiteout(原new)
         \> ovlrd->flags |= RENAME_EXCHANGE
    # 如果old dentry不需要whiteout，并且是一个目录，new是一个whiteout
    # is_dir, 表示old 是否是一个dir
    -- else if (is_dir && ovl_dentry_is_whiteout(new))
       # 这个还需要重新理解下，可能需要理解下 opaque/impure状态
       # 但是我们的场景不涉及这个内容
       \> ovlrd->flags |= RENAME_EXCHANGE
       => ovlrd->cheanup_writeout = true
# old copy 到 upper
=> ovl_copy_up(old)
# 将 new的父目录 copy 到upper
=> ovl_copy_up(new->d_parent)
=> if (!ovlrd->overwrite)
   # 如果不覆盖，则需要将new 也copy到upper
   => ovl_copy_up(new)
# 如果覆盖，并且new也存在
-- else if (d_inode(new))
   => ovl_nlink_start(new)
   => ovlrd->update_nlink = true
=> if (!ovlrd->update_nlink)
   => ovl_want_write(old)
```

ovl_nlink_start
* **作用** : 的核心作用是**在执行可能==改变硬链接数量==的操作之前，做好==链接计数的持久化准备==，并保证这些操作与 copy-up 之间的互斥。**

```cpp
ovl_nlink_start
# ovl_dentry_has_upper_alias:
#   当前这个具体的文件是否已经在 upper 层存在对应的目录项
#
# 如果需要index, 并且在upper中没有 dentry, 则需要copyup
=> if (ovl_need_index(dentry) && !ovl_dentry_has_upper_alias(dentry))
   => ovl_copy_up(dentry)
#  再次获取copy up的锁
=> ovl_inode_lock_interruptible(inode)
#  尝试获取对dentry 所在挂载点的写权限？？
=> ovl_want_write(dentry)
# linux不允许用户态创建目录硬链接，所以这里会跳过目录处理。
# 没有开 index=on, 也不需要特殊处理。
=> if (d_is_dir(dentry) || !ovl_test_flag(OVL_INDEX, inode))
   => return 0;
=> with_ovl_creds(dentry->d_sb)
   => ovl_set_nlink_upper(dentry)
      # 更新upper中的 nlink number
      => ovl_set_nlink_common(dentry, ovl_dentry_upper(dentry), "U%+i");
         => len = snprintf(buf, , format, (int)(inode->i_nlink) - realinode->i_nlink);
         => ovl_setxattr(OVS_FS(inode->i_sb), ovs_dentry_upper(dentry),
                         OVL_XATTR_LINK, buf, len);
```

`ovl_need_index`:
```cpp
ovl_need_index
=> lower = ovl_dentry_lower(dentry)
#  如果lower 存在, 并且开启了 index=on, 才会继续走起他判断
=> if (!lower || !ovl_indetxdir(dentry->d_sb))
   => return false
#  如果开启了 index=on,nfs_export=on, 则无其他条件的返回true
#  也就是对所有的文件/目录创建index
=> if (ovl_index_all(dentry->d_sb))
   => return true;
#  如果不是目录，并且lower 中的inode i_nlink > 1(也就是存在硬链接)
=> if (!d_is_dir(lower) && d_inode(lower)->i_nlink > 1)
   => return true
=> return false;
```

## ovl_rename_upper
```cpp
ovl_rename_upper
=> 局部变量赋值 {
     # 获取原old_dentry, new_dentry (dentry in overlay)
	 struct dentry *old = ovlrd->old_dentry;
	 struct dentry *new = ovlrd->new_dentry;
	 # 获取old_dentry, new_dentry 的 目录在upper中的dentry 
	 struct dentry *old_upperdir = ovl_dentry_upper(old->d_parent);
	 struct dentry *new_upper_dir = ovl_dentry_upper(old->d_parent);
   }
# 此时，old和new 都进入了upper

# 此时要走 upper 的 rename 流程
=> rd.mnt_idmap = ovl_upper_mnt_idmap(ofs);
=> rd.old_parent = old_upperdir;
=> rd.new_parent = new_upperdir;
=> rd.flags = ovlrd->flags;

# 此时ovlrd->old,new 仍然是指向overlay中的目录

# lookup and lock names for rename with permissing checking
# 走完 start_renaming old_dentry 和 new_dentry 都换成了upper中的 dentry
=> err = start_renaming(&rd, 0,
		&QSTR_LEN(old->d_name.name, old->d_name.len),
		&QSTR_LEN(new->d_name.name, new->d_name.len));
# 这里似乎发生了 old upper 的更换（不知道什么原因，直接返回 ESTALE)
=> if (!ovl_matches_upper(old, rd.old_dentry)) goto out_unlock;
=> old_opaque = ovl_dentry_is_opaque(old);
=> new_opaque = ovl_dentry_is_opaque(new);
# 如果new 存在，并且 upper 也存在
=> if (d_inode(new) && ovl_dentry_upper(new))
   # ovlrd->opaquedir
   # 用于保存 OverlayFS 在 rename 操作过程中创建
   # 的临时不透明空目录的 dentry，
   # 用于替换包含 whiteout 的目标目录。
   # TODO 这个地方先不纠结，总之做了一些statle检测
   \> if (ovlrd->opaquedir)
      \> if (rd.new_dentry != ovlrd->opaquedir) goto out_unlock
   -- else
      \> if (!ovl_matches_upper(new, rd.new_dentry)) goto out_unlock
-- else //先忽略。。TODO

# old dentry inode 和 new dentry inode 是一个inode？
# TODO 这个我得测试下
=> if (rd.old_dentry->d_inode == rd.new_dentry->d_inode) goto out_unlock
=> err = 0
# 如果old dentry 索引的是 lower，或者merge.

# ...（忽略很多暂不看 #TODO)

=> err = ovl_do_rename_fd(&rd);
   # 对upper层进行rename
   => vfs_rename()

```

> [!bug] `ovl_rename_upper()` 中有两个连续的 `err = -ESTALE`, 看起来没什么用
## ovl_link
```cpp
ovl_link
# 将old copy up
=> ovl_copy_up(old)
# 将old file 所在的目录 copy up
=> ovl_copy_up(new->d_parent)
=> ovl_nlink_start(old)
=> if (ovl_is_metacopy_dentry(old))
   => ovl_set_link_redirect(old)
# 这里需要注意下!
# inode 是从old 的 inode!!!!!!,这也就意味着, new 将直接引用 inode
=> inode = d_inode(old)
=> ovl_create_or_link(new, inode,
			&(struct ovl_cattr) {.hardlink = ovl_dentry_upper(old)},
			ovl_type_origin(old));
```
## ovl_copy_up
```cpp
ovl_copy_up
=> # disconnected 流程先不看 TODO
=> ovl_copy_up_flags(dentry, 0)
   # 如果仅仅做metacopy up  则不需要lowerdata
   # 和 metacopy 有关暂不关注
   => ovl_verify_lowerdata(dentry)
  
   => while (!err)
      # 如果已经做了copied up, 直接break
      \> if (ovl_already_copied_up(dentry, flags))
         \> break
      => next = dget(dentry)
      # copyup不仅仅要copy这个文件，还要copy 该文件所在的dentry
      => for (;disconnected;)
         \> parent = dget_parent(next);
         #  查看parent是否在 upper
         => if (ovl_dentry_upper(parent))
            # 如果在直接break
            \> break
         # 如果不在则，做类似于递归的操作，将parent 也copyup
         => dput(next)
         => next = parent;
      // in while(!err)
      => with_ovl_creds
         # next，parent 都是 overlay 中的 dentry
         => ovl_copy_up_one(parent, next, flags);
```

ovl_copy_up_one:
```cpp
ovl_copy_up_one
# build struct ovl_copy_up_ctx by params
=> ctx = {parent, dentry, ovl_workdir(dentry)}
# 获取lowerpath
=> ovl_path_lower(dentry, &ctx.lowerpath);
=> # 略过 metadata ccopy 部分
=> ovl_copy_up_start(dentry, flags)
   => inode = d_inode(dentry);
   => ovl_inode_lock_interruptible(inode)
   => if (ovl_already_copied_up_locked(dentry, flags))
        # ovl_already_copied_up_locked
        # 我们这里只看第一个大条件
        # 也就是存在，存在upper_alias (这个和index = on 又关系)
        => if (ovl_dentry_upper(dentry) && 
              (ovl_dentry_has_upper_alias(dentry) || disconnected) &&
              !ovl_dentry_needs_data_copy_up_lockup(dentry, flags))
           \> return true
        => return false
      \> err = 1;
   -- else
      # 因为要做copyup， 所以需要查看upper 层 是否支持写
      => err = ovl_get_write_acceess(dentry)
# 如果upper不存在
=> if (!ovl_dentry_upper(dentry))
   \> ovl_do_copy_up(&ctx)
# TODO
=> if (!err && parent && !ovl_dentry_has_upper_alias(dentry))
   \> ovl_link_up(&ctx)
# TODO
=> if (!err && ovl_dentry_needs_data_copy_up_locked)
   > err = ovl_copy_up_meta_inode_data(&ctx)
=> ovl_copy_up_enqd(dentry)
=> do_delayed_call(&done)
```

## ovl_create_or_link
```cpp
ovl_create_or_link
=> if (attr->hardlink)
   \> return ovl_create_handle_whiteouts(dentry, inode, attr, origin)
=> scoped_class(,,,)
   => if(IS_ERR(cred))
      \> return PTR_ERR(cred)
   => return ovl_create_handle_whiteouts(dentry, inode, attr, origin)
```

> [!note] 无论哪个流程,  最终以相同的参数走到 `ovl_create_handle_whiteout()`。 而两个代码分支的原因，不在这里纠结

`ovl_create_handle_whiteouts`
```cpp
ovl_create_handle_whiteouts
# 如果在upper层没有whiteout
=> if (!ovl_dentry_is_whiteout(dentry))
   # 则直接在upper层新建文件
   => return ovl_create_upper(dentry,inode,attr,origin);
# 否则需要特殊处理upper 中的现存的 whiteout文件
=> ovl_create_over_whiteout()
```

`ovl_create_upper`
```cpp
ovl_create_upper
# 找到upper所在的 dir
=> upperdir = ovl_dentry_upper(dentry->d_parent)
# 从overlay dentry 中提取 qstr, 以便之后，从upper alias dir dentry
# 中找到 upper alias dentry
=> qname = QSTR_LEN(dentry->d_name.name, dentry->d_name.len)
# 该函数会返回 upper dentry
=> newdentry = ovl_start_create_upper(ofs, upperdir, &qname)
   # 从parent 中找到 name 的dentry
   => start_creating(ovl_upper_mnt_idmap(ofs), parent, name)
      => err = lookup_one_common(idmap, name, parent)
      # !!!!这里需要注意, 如果能找到，则返回 positive dentry, 而不是EEXIST
      => if (err)
         \> return ERR_PTR(err);
   # 如果找不到, 则新创建
   # 这里不纠结细节
   => start_dirop(parent, name, LOOKUP_CREATE);
# 走到这里，如果没有保存，一定拿到了一个新创建的/现存的 dentry
# 该函数的目的，是让新创建的 upper dentry, 在upper层表现出正确的行为, 或者说
# 按照overlay的要求，在upper层建立合适的inode
=> newdentry = ovl_create_real(ofs, upperdir, newdentry, &qname)
   => if (attr->hardlink)
	  => ovl_do_link(ofs, attr->hardlink, dir, newdentry)
	     # 在vfs层，建立 newdentry 和attr->hardlink 的 link关系
	     => vfs_link(
	          attr->hardlink:old_dentry,
	          dir:dir,
	          newdentry:new_dentry);
   => else 
      => 先不看 #TODO
//finish action started with start_creating() and return result...
//不太懂
=> end_creating_keep(newdentry)
=> ...
=> ovl_dir_modified(dentry->d_parent, origin)
=> ovl_instantiate(dentry->d_parent, origin)
```

`ovl_instantiate`
**作用**: 在 `upper` 层成功创建文件或硬链接之后，建立 overlay dentry、overlay inode 和 upper dentry 之间的关联，使 overlay dentry 从 negative 变成 positive。(其实就是将inode关联dentry，将inode 和 upper 联系起来) 

> [!note] 但是需要注意，当进入到`ovl_instantiate()` 时， `dentry` 已经被加入到hash。更进一步，进入`ovl_link()` 时， dentry 已经被hash

```cpp
ovl_instantiate
# 设置 OVL_E_UPPER_ALIAS flags, 表示 ovl dentry 已经在upper存在实际的目录项
=> ovl_dentry_set_upper_alias(dentry)
=> if (!hardlink)
   # 如果不是hardlink 则尝试分配 inode
   \> inode = ovl_get_inode()
   => if (IS_ERR(inode))
      \> reutrn PTR_ERR(inode)
   # TODO 还需要看下
   => if (inode == oip.newinode)
      \> ovl_set_flag(OVL_UPPERDATA, inode)
-- else
   //从overlaydentry->inode中获取 对应的overlay upper/lower的inode
   //和 newdentry 对应的inode 做对比，正常来说，inode是一个
   => WARN_ON(ovl_inode_real(inode) != d_inode(newdentry));
   # 这里为什么要dput(newentry)呢? 
   # #TODO
   => dput(newdentry)
   # 增加link的引用计数
   => inc_nlink(inode);
=> if (tmpfile)
   => d_mark_tmpfile(tmpfile, inode)
# 见vfs 文章
=> d_instantiate(dentry, inode);
# dentry 已经被hash, 这里设置为 revalidate
=> ovl_dentry_init_reval(dentry, ovl_dentry_upper())
=> ovl_dentry_init_flags(,,, OVL_D_REVALIDATE)
   => if (upperdentry)
      # 先赋值upperdentry 的 d_flags
      \> flags |= upperdentry->d_flags;
   # 再获取所有 lower的flags
   => for (i=0; i < ovl_numlower(oe) && lowerstack[i].dentry; i++) 
      \> flags |= lowerstack[i].dentry->d_flags;
   # 再将上面 lower/upper 的集合flags 的mask bit 设置到 dentry->d_flags
   => spin_lock(&dentry->d_lock)
   => dentry->d_flags &= ~mask;
   => dentry->d_flags |= flags & mask;
   => spin_unlock()
```
## misc funciton set

### ovl_dentry_has_upper_alias

```cpp
/*
 * For hard links and decoded file handles, it's possible for ovl_dentry_upper()
 * to return positive, while there's no actual upper alias for the inode.
 * Copy up code needs to know about the existence of the upper alias, so it
 * can't use ovl_dentry_upper().
 */
bool ovl_dentry_has_upper_alias(struct dentry *dentry)
{
	return ovl_dentry_test_flag(OVL_E_UPPER_ALIAS, dentry);
}
```

> [!note] 对于某硬链接/file handle 解码(file handle 这个先不考虑) 得到的dentry, `ovl_dentry_upper()`可能会获得正值，但是它实际上在 upper 从没有实际的inode alias。Copy up 代码需要知道这个 alias upper 是否存在。

#  附录
## A.1 Metacopy + fs-verity

## A.2 Data-only lower layers
```sh
mount -t overlay overlay -o  \
  lowerdir=/metadata::/blobs /merged
```

| 目录       | 作用  |
| -------- | --- |
| metadata |     |
| blobs    |     |
| merged   |     |

> [!note] Data-only lower layers 是建立在 `metacopy` 之上的feature.



## A.3 overlay index

`overlay` index feature 的几个策略

| 挂载参数                       | 索引策略                              |
| -------------------------- | --------------------------------- |
| `index=off,nfs_export=off` | 不建立索引                             |
| `index=on,nfs_export=off`  | 仅对 lower 层具有多个硬链接的非目录文件建立索引       |
| `index=on,nfs_export=on`   | 对所有发生 copy-up 的 lower 对象建立索引，包括目录 |

再看 `ovl_need_index`中的各个条件
* `ovl_indexdir()` :  判断是否开启 `index=on`, 如果开启了，返回 `workdir` 所在的目录`work/index`
* `ovl_index_all()`: 判断是否开启了`index=on,nfs_export=on`
* `!d_is_dir(lower) && d_inode(lower)->i_nlink > 1`: 如果是第三种配置，仅对有硬链接引用的 ==文件==建立索引。
