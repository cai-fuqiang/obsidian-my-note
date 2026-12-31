# fs/dcache.c

<!-- code-outline format=1 -->
## __d_alloc_parallel() · d74658b9
- [__d_alloc_parallel()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L2892-L3007) <!-- co-type function --> ^co-34801a36d5d3
  - [检查并行查找中的候选项](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L2952-L2958) 依次核对哈希、父目录和名称。 <!-- co-type block --> ^co-lookup-match
  - [等待已有查找完成](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L2978-L2979) 持有候选项的引用，再等待查找结束。 <!-- co-type block --> ^co-lookup-wait
  - [复核并返回已有目录项](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L2986-L2997) 检查哈希、父目录、哈希表成员资格和名称。匹配时释放预分配项。 <!-- co-type block --> ^co-lookup-recheck
  - [登记新建的目录项](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L2999-L3002) 未命中时将新项加入并行查找表。 <!-- co-type block --> ^co-lookup-new
  - [丢弃失配项并重试](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3003-L3006) 解锁并释放候选项，然后回到 retry。 <!-- co-type block --> ^co-lookup-retry

<!-- code-outline format=1 -->
## d_alloc_parallel() · d74658b9
- [d_alloc_parallel()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3009-L3035) <!-- co-type function --> <!-- co-group co-a714f5ce3ebe2ded --> ^co-11954677d63d
  - [L3015](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3015) 💬 不仅要创建文件，还要 1. 保证其实唯一的，并
  - [__d_alloc_parallel()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3034) <!-- co-type call --> [[#^co-34801a36d5d3|函数定义]] ^co-e3af811616c1

<!-- code-outline format=1 -->
## __d_move() · d74658b9
- [__d_move()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3254-L3337) <!-- co-style default none --> <!-- co-type function --> ^co-3c0d874d593d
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
    - [old_parent = dentry->d_parent;](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3266) old parent 赋值为 源的 父目录 <!-- co-type block --> ^co-e8f38031ce12
    - [p = d_ancestor(old_parent, target);](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3267) old_parent 是否是target祖先 <!-- co-style default layers --> <!-- co-type block --> ^co-fd6a3b923cdc
    - [if (IS_ROOT(dentry))](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3268-L3270) 如果 `dentry`(源)是`root`，说明源是目的祖先，则报`BUG()`, 否则仅仅对目标的 d->parent 加锁 <!-- co-type flow --> ^co-7fdc95f9e428
      <!-- co-detail -->
      有两点需要说明:
      1.  `dentry` 如果是root，则说明`dentry->parent == dentry`, 则源是目的祖先
      2.  如果源不是目的祖先，因为`dentry` 没有 `parent`(或者说parent 是他自己), 则不需要对源parent 加锁，只需要对目的加锁
      <!-- /co-detail -->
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
  - [开始更新 d_seq](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3291-L3292) 先更新源，再更新目标的序列计数。 <!-- co-type block --> ^co-seq-begin
  - [从哈希表摘下两个目录项](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3294-L3298) 只处理仍在哈希表中的目录项。 <!-- co-type block --> ^co-unhash-pair
  - [非交换路径下复制目标名称](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3301-L3307) 源目录项移到目标父目录，取用目标名称并调整父目录引用计数。 <!-- co-type block --> ^co-move-name
  - [重新挂接源目录项](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3317-L3322) 更新子项链表并把源目录项放回哈希表。 <!-- co-type block --> ^co-rehash-source
  - [结束更新 d_seq](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3324-L3325) 先结束目标的写序列，再结束源的写序列。 <!-- co-type block --> ^co-seq-end

<!-- code-outline format=1 -->
## d_move() · d74658b9
- [d_move()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3339-L3354) 将dentry move 到 target <!-- co-style default square-function --> <!-- co-type function --> ^co-1729289834a5
  - [L3344](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3344) 💬 最终会更新dcache
  - [__d_move()](https://github.com/cai-fuqiang/linux/blob/d74658b96e25068f71203c4be3d2c2c827f8b10c/fs/dcache.c#L3351) <!-- co-type call --> [[#^co-3c0d874d593d|函数定义]] ^co-4f5322800e19
