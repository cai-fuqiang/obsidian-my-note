---
created: 2026-09-29T09:52:27+08:00
modified: 2026-09-30T15:06:36+08:00
---
# struct mmu_notifier
| 成员    | 类型                      | 解释                                       |
| ----- | ----------------------- | ---------------------------------------- |
| hlist | struct hlist_node       | 用于串联到 `mm->notifier_subscriptions->list` |
| ops   | struct mmu_notifier_ops | 相关回掉                                     |
| mm    | struct mm_struct        | 用来track的 mm_struct (对于kvm来说，是当前进程)       |
| rcu   | struct rcu_head         |                                          |
| used  | unsigned int            |                                          |

对于使用者来说，最重要的是定义好  `mmu_notifier_ops`，并将该数据结构，通过`mmu_notifier_register`注册。