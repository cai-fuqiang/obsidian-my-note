---
type: literature
status: reading
category:
summary:
created: 2026-09-24T20:20:36+08:00
modified: 2026-09-28T13:28:17+08:00
QA:
---

# summary

> [!summary]
> `= this.summary`

# 引用

## 数据结构

### tdp_iter

| 成员                  | 注释                                                                                                                                                                                  | 解释                                                                                                                             |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| next_last_level_gfn | The iterator will traverse the paging structure towards the mapping for this                                                                                                        | tdp最终要做到`GFN->PFN`的映射,该成员表示该`GFN`                                                                                              |
| yielded_gfn         | The `next_last_level_gfn` at the time when the thread last yielded. Only yielding when the `next_last_level_gfn != yielded_gfn` helps ensure forward progres                        | 线程上一次让出时的`next_last_level_gfn`                                                                                                 |
| pt_path[]           | Pointers to the page tables traversed to reach the current                                                                                                                          | 指向到达当前SPTE所遍历的各级页表的指针                                                                                                          |
| sptep               | A pointer to the cu                                                                                                                                                                 | current SPTE                                                                                                                   |
| gfn                 | The lowest GFN mapped by the curr                                                                                                                                                   | current SPTE 所映射的lowest GFN                                                                                                    |
| root_level          | The level of the root page given to th                                                                                                                                              | root page所在的level                                                                                                              |
| min_level           | The lowest level the iterator should                                                                                                                                                | iterator所到达的最小的level                                                                                                           |
| level               | The iterator's current level within the pa                                                                                                                                          | iterator 所处的current level                                                                                                      |
| as_id               | The address space ID, i.e. SMM vs. regular<br>                                                                                                                                      |                                                                                                                                |
| old_spte            | A snapshot                                                                                                                                                                          |                                                                                                                                |
| yielded             | True if KVM dropped mmu_lock and yielded in the middle of a walk, in which case tdp_iter_next() needs to restart the walk at the root level instead of advancing to the next entry. | 当为true时，表示 该流程之前放弃过 mmu_lock(), 在遍历过程中，将lock让渡给了其他线程。在这种情况下，`tdp_iter_next()`需要从root level 重新遍历，而不是继续前进。（因为前面已经遍历过的映射关系可能发生改变） |

# API

## 顶层API

| API name               | 参数                         | 注释                                              | 解释                                 | 用途                                                          | 锁处理                                                                                                     |
| ---------------------- | -------------------------- | ----------------------------------------------- | ---------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| kvm_tdp_mmu_handle_gfn | **range**<br/> **handler** |                                                 | 遍历GFN range， 调用handler 处理每个spte    | 不用于TDP的增删，仅用于对 SPTE的更改和读取，例如change age操作                    | 在调用`tdp_root_for_each_leaf_pte`遍历宏前后，加 `rcu_lock`<br/><br/>**NOTE**: 该过程不会加 `kvm->mmu_lock` 任何形式的锁(R/W) |
| tdp_mmu_zap_leafs      | **can_yield**: 该过程是否能yield | 见[[tdp_mmu总结#A.2 tdp_mmu_zap_leafs 注释\|附录 A.2]] | 当设置了`can_yield`并发现有锁争用时，释放锁，并yield | 遍历`[start, end)` GFN range, 将该range 覆盖的SPTE 都置为 NOT PRESENT | 首先，在遍历前后，加 `rcu_lock`, 另外，该函数调用前会加写锁。在遍历过程中，如果`can_yield`为true，且发现了锁争用，则释放锁，并`yield`                    |
| kvm_tdp_mmu_map        |                            |                                                 |                                    |                                                             |                                                                                                         |


## yield 相关API

* tdp_mmu_iter_cond_resched
**注释部分**
```
Yield if the MMU lock is contended or this thread needs to return control
to the scheduler.

If this function should yield and flush is set, it will perform a remote
TLB flush before yielding.

If this function yields, iter->yielded is set and the caller must skip to
the next iteration, where tdp_iter_next() will reset the tdp_iter's walk
over the paging structures to allow the iterator to continue its traversal
from the paging structure root.

Returns true if this function yielded.
```

**解释**:
* **yield 时机**: `mmu_lock` 被争抢 或者 thread 需要退回到 调度器(`need_resched()`)
* **flush行为**: 在 **yield之前如果发现flush is set**, 执行一个 remote TLB flush
* **after yielded caller 处理**: 如果该function yields, iter->yielded 将会被设置，而 调用者**必须打断 next iteration, `tdp_iter_next()` 将会重制`tdp_iter` 并将其重置到 paging structure root**
* **返回值**: 如果function 经过了 yield 处理，返回true

## 遍历API

| API name                   | 注释                                                                                                                                                    | 解释                                                                                                                                                                                          |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| for_each_tdp_pte_min_level | Iterates over every SPTE mapping the GFN range `[start, end)` in a  preorder traversal                                                                | **==前序==遍历用于映射GFN `[start, end)`range的**                                                                                                                                                    |
| tdp_iter_start             | Sets a TDP iterator to walk a pre-order traversal of the paging structure rooted at root_pt, starting with the walk to translate next_last_level_gfn. | 初始化一个 pre-order traversal的 TDP iterator                                                                                                                                                     |
| tdp_iter_restart           | Return the TDP iterator to the root PT and allow it to continue its traversal over the paging structure from there.                                   | 相当于将 TDP iterator 再次重制到root_pt, 重新在走一次遍历。该函数在两个流程中可能会调用: <br/>1. `tdp_iter_start()`(刚开始遍历时候) 2. yield相关流程(被打断，可能会有页表项的变动，需要重新遍历)                                                            |
| tdp_iter_next              | 见附录 A.1                                                                                                                                               | 该函数是tdp前序遍历的主要算法实现<br/>1. current SPTE 不是最后一级，或者不是not -present, 就向下前进<br/>2. 如果不能向下前进，就在该spt中横向前进<br/>3.如果不能横向前进，比如遍历到了该SPTE的最后一个index， 则向上前进，向上前进后，在横向前进<br/> **NOTE: 该函数注释并未讲 yield相关流程** |
| tdp_iter_refresh_sptep     | Recalculates the pointer to the SPTE for the current GFN and level and reread the SPTE.<br>                                                           | 根据当前{GFN, level} 重新计算 sptep 以及其指向的值。常用作`level`变更后重新计算 `sptep`位置。例如向下，向上遍历，以及restart                                                                                                         |
## 底层API

> [!notion] 整个的遍历过程，就是对 `page table tree` 做深度优先遍历，但是他不是二叉树，而是512叉树。

| API name      | 注释                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 解释                                                                                                                                     | 简述   | 结束时机                          |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ---- | ----------------------------- |
| try_step_down | ==Steps down one level== in the paging structure towards the ==goal GFN==. Returns <mark style="background:#d3f8b6">true</mark> if the iterator was <mark style="background:#d3f8b6">able to step down a level</mark>, <mark style="background:#fdbfff">false otherwise.<br>                                                                                                                                                                        | 朝着目标GFN向 深遍历，也就是向深遍历<br><font color="#ff0</mark>000">返回值: </font><br>true:遍历到下一层 <br/>false:其他                                         | 向下遍历 | spte not present;遍历到min_level |
| try_step_side | ==Steps to the next entry== in the current page table, ==at the current page table level==. The next entry could point to a page backing guest memory or another page table, or it could be non-present. Returns<mark style="background:#d3f8b6"> true if the iterator was able to step to the next entry in the page table</mark>, <mark style="background:#fdbfff">false if the iterator was already at the end of the current page table.</mark> | 在该层page table 步进一次。也就是找到下个该页表的下一项.   True表示能够找到下一项（无论其是否present, 是否present 应该有向深遍历 `try_step_down`负责)，False表示遍历到了pagetable 末尾，需要再向上遍历了 | 横向遍历 | 遍历到页表结尾                       |
| try_step_up   | Tries to traverse back up a level in the paging structure so that the walk can continue from the next entry in the parent page table. Returns true on a successful step up, false if already in the root page.<br>                                                                                                                                                                                                                                  | 向上遍历, 回到parent paging structure，以便在parent paging struct 中做横向遍历                                                                         | 向上遍历 | 遍历到root level                 |





## 附录
### A.1 tdp_iter_next注释
```
Step to the next SPTE in a pre-order traversal of the paging structure.
To get to the next SPTE, the iterator either steps down towards the goal
GFN, if at a present, non-last-level SPTE, or over to a SPTE mapping a
higher GFN.

The basic algorithm is as follows:
1. If the current SPTE is a non-last-level SPTE, step down into the page
   table it points to.
2. If the iterator cannot step down, it will try to step to the next SPTE
   in the current page of the paging structure.
3. If the iterator cannot step to the next entry in the current page, it will
   try to step up to the parent paging structure page. In this case, that
   SPTE will have already been visited, and so the iterator must also step
   to the side again.
```

## A.2 tdp_mmu_zap_leafs 注释
```
If can_yield is true, will release the MMU lock and reschedule if the scheduler needs the CPU or there is contention on the MMU lock. If this function cannot yield, it will not release the MMU lock or reschedule and the caller must ensure it does not supply too large a GFN range, or the operation can cause a soft lockup.

如果 `can_yield` 为真，则在调度器需要 CPU 或 MMU 锁存在争用时，将释放 MMU 锁并重新调度。如果该函数无法让出，则不会释放 MMU 锁或重新调度，调用方必须确保其提供的 GFN 范围不要过大，否则该操作可能导致软锁死。
```
# related

## 其他引用笔记

# TODO