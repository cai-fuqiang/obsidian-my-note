# 数据结构

## nameidata
| 成员        | 类型              | 作用                  |
| --------- | --------------- | ------------------- |
| path      | path            |                     |
| qstr      | last            |                     |
| root      | path            |                     |
| inode     | inode *         | path.dentry.d_inode |
| flags     | unsigned int    |                     |
| state     | ^               |                     |
| seq       | unsigned        |                     |
| next_seq  | ^               |                     |
| m_seq     | ^               |                     |
| r_seq     | ^               |                     |
| last_type | enum last_teype |                     |
| depth     |                 |                     |
## nd flags
| value           | 作用                                                                                                                                                                                                                                                                      |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ND_ROOT_PRESET  | 表示 `path.root` 已经由调用者设置了                                                                                                                                                                                                                                                |
| ND_ROOT_GRABBED | 调用者已经通过`get_fs_root()`获取了根目录的引用计数                                                                                                                                                                                                                                       |
| ND_JUMPED       | 路径解析发生跳转。<br><br>表示当前的 dentry **不是通过常规的目录项名称查找获得的**，而是因为某些特殊原因“跳转”到的<br><br>由于这种“跳转”绕过了正常的基于名称的查找，文件系统**没有被要求对名称进行完整重新验证**（`d_revalidate()`）。因此，为了确保 inode 的有效性，内核在解析完成时会检查 `ND_JUMPED`。如果设置了，则会调用 **`d_weak_revalidate()`** 进行一次“弱验证”，以确认 inode 仍然有效，这在网络文件系统等场景中至关重要。 |
## lookup flags

| value             | 作用                                                                                                                                                                                                                               |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| LOOKUP_FOLLOW     | 如果遇到了挂载点，直接进入挂载点所mount的文件系统                                                                                                                                                                                                      |
| LOOKUP_RCU        | 走 RCU-walk                                                                                                                                                                                                                       |
| LOOKUP_REVAL      | `LOOKUP_REVAL` 的核心作用是**强制文件系统放弃对缓存的信任，向底层存储（通常是网络或分布式后端）重新验证路径中组件的有效性**。                                                                                                                                                         |
| LOOKUP_MOUNTPOINT | 在重点下沉到覆盖的挂载，并跳过重验证。<br><br>典型的操作就是`unmount`, 需要在unmount 的路径的终点下沉。<br><br>另外，关于重验证工作：如果要卸载的是一个**失效的 NFS 挂载**，此时 NFS 服务器可能已经无响应。如果路径查找过程尝试去“重验证”这个挂载点，就可能会卡住或失败，导致**根本无法执行卸载操作**。<br><br>**所以 , LOOKUP_MOUNTPOINT 则舍弃了revalidate** |
| LOOKUP_CACHED     | only do cached lookup<br><br>**==和 `LOOKUP_RCU`绑定,== 它本质上是 `LOOKUP_RCU` 的一个子集或修饰符，要求路径解析必须全程在 RCU-walk 模式下完成，不能回退到可能阻塞的常规引用计数模式。**                                                                                               |
| LOOKUP_PARENT     | Looking up final parent in path<br><br>lookup 的终点是，当前目标文件的父目录                                                                                                                                                                    |


# 流程
## filename_lookup
```cpp
filename_lookup
=> set_nameidata(&nd, dfd, name, root)
# 先走 RCU_LOOKUP
=> retval = path_lookupat(&nd, flags | LOOKUP_RCU, path)
# 如果 返回值 为 ECHILD, 则尝试不增加任何新的flags标志, 继续调用
=> if (unlikely(retval == -ECHILD))
   => retval = path_lookupat(&nd, flags, path)
# 如果上面两次调用任意一次返回 -ESTALE，则走一遍 LOOKUP_REVAL
=> if (unlikely(retval == -ESTALE))
   => retval = path_lookupat(&nd, flags | LOOKUP_REVAL, path);
=> if (likely(!retval))
   => audit_inode()
=> restore_nameidata()
```

## path_lookupat

path_lookupat
```cpp
path_lookupat
=> s = path_init(nd, flags)
```

### path_init
**作用**: 确认路径遍历的起点
```cpp
path_init
=> if (flags & LOOKUP_RCU)
   \> rcu_read_lock()
```


### link_path_walk
**作用**: 负责遍历路径中的各个目录，直到最后一个路径分量的父目录（也就是目标文件的父目录)。将最后一个目录分量的名称保存下载，交给调用者。

> [!important] 是Linux VFS 路径解析的核心函数

```cpp
link_path_walk
=> nd->last_type = LAST_ROOT;
# 只遍历到父目录
=> nd->flags |= LOOKUP_PARENT;
# 如果是/, 跳过，并跳过 //////这种场景
=> if (*name == '/') {
		do {
			name++;
		} while (unlikely(*name == '/'));
	}

# 待调查	TODO
=> if (unlikely(!*name)) {
	   nd->dir_mode = 0; // short-circuit the 'hardening' idiocy
	   return 0;
   }
# 循环遍历一直遍历到目标文件的父目录, 或者出错.
=> for(;;)
   # 循环处理路径中的每个子path
   # 见下面
```

循环处理路径中的每个子`path`代码:
```cpp
#### 循环处理路径中的每个子path
#
# 使用例子 /home/a.txt 讲解这段代码, 走到这里 name指向 home/a.txt
#
# 获取 home 的hash值，并将最后几个字符获取放入 lastworld中(在这个例子中，是home), 并以小端
# 存储
#
# 另外 返回值，返回了 name + len(home), 相当于name指向 /a.txt, 并将
# nd->last.hash
# nd->last.len
# 赋值
=> name = hash_name(nd, name, &lastword)
=> switch(lastword)
   # 表示 .. 
   \> LAST_WORD_IS_DOTDOT
      => nd->last_type = LAST_DOTDOT;
      nd->state |= ND_JUMPED;
      break
   # 表示.
   \> LAST_WORD_IS_DOT
      => nd->last_type = LAST_DOT;
      break
\> default
   => nd->last_type = LAST_NORM;
   => nd->state &= ~ND_JUMPED;
# 如果name 为 '\0' ,  也就是字符串末尾, 则返回 OK
=> if (!*name)
   \> return OK;
# 如果不是 NULL，则是 '/', 跳过这些字符
=> do {
     name++;
   } while (unlikely(*name == '/'));
# 跳完后，name指向 a.txt
## name没了, 表示是最后一次walk
=> if (unlikely(!*name)) {
   =>
-- else
   # name还有, 表示不是最后一次walk
   => link = walk_component(nd, WALK_MORE);
```

`walk_component()`
```cpp
walk_component
# 如果不是 LAST_NORM
=> if (unlikely(nd->lastv_type != LAST_NORM))
   \> 略
# 尝试通过快速方式获取到dentry(通过cache: dcache)
=> dentry = lookup_fast(nd)
=> if (IS_ERR(dentry)) return ERR_CAST(dentry)
=> if (unlikey(!dentry))
   => dentry = lookup_slow(&nd->last, nd->path.dentry, nd->flags)
   => if(IS_ERR(dentry)) return ERR_CAST(dentry)
=> if (unlikely)
   => 
```

## lookup_fast
**作用** : 是Linux
## d_lookup

**作用**: 在dentry 中search 指定名称的 `dentry

| 参数        | 类型       | 作用                |
| --------- | -------- | ----------------- |
| parent    | dentry * | 要遍历的父目录           |
| name      | qstr *   | 在父目录中，要查找的文件名称    |
| *ret*:返回值 | dentry * | 返回要查找文件的 `dentry` |

流程如下:
```cpp
d_lookup
=> do {
       seq = read_seqbegin(&rename_lock)
       dentry = __d_lookup(parent, name)
       if (dentry)
          break;
   } while (read_seqretry(&rename_lock))
```

> [!note] `__do_lookup` 用来从`parent, name`

# 附录
## A.1 LOOKUP_DOWN
**作用**: `LOOKUP_DOWN`的作用是在 `path_init()` 后，**检查这个==起点有没有被挂载点覆盖==**

我们举一个简单的例子:
```sh
cd /mnt/data
touch a.txt
mount -t tmpfs tmpfs /mnt/data
```

此时执行:
```sh
ls .
ls /mnt/data
```
我们期望能看到
* 第一条命令能看到 a.txt
* 第二条命令看不到 a.txt
```cpp
[root@raw-task3-review1-v2-source mount_test]# cd mnt/
[root@raw-task3-review1-v2-source mnt]# touch a.txt
[root@raw-task3-review1-v2-source mnt]# mount -t tmpfs tmpfs /export/wfq/test/mount_test/mnt/
[root@raw-task3-review1-v2-source mnt]# ls a.txt
a.txt
[root@raw-task3-review1-v2-source mnt]# ls /export/wfq/test/mount_test/mnt/
```

> [!summary] 所以，一般的LOOKUP 不在起点进入挂载点。

而什么场景下会使用 `LOOKUP_DOWN`呢?

一个典型的调用是:  `mntns_install()`, 用于切换 mount namespace
```cpp
/* Find the root */
err = vfs_path_lookup(mnt_ns->root->mnt.mnt_root,
                      &mnt_ns->root->mnt,
                      "/", LOOKUP_DOWN, &root);
```

切换 mount namespace 时，需要找到目标 namespace 中实际可见的根挂载，因此需要从指定的起点向下穿越挂载层级。