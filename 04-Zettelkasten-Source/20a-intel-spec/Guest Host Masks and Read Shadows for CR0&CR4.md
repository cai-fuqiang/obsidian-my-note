---
type: literature
status: reading
category:
summary: 控制Guest访问CR0/CR4的行为
created: 2026-09-24T16:16:09+08:00
modified: 2026-09-30T15:05:08+08:00
QA:
---

# summary

> [!summary]
> `= this.summary`

# 引用

VM-exection fields 中分别为 控制 guest 访问(R/W)`CR0`, `CR4`  的行为，搞了如下字段: 
* guest/host marks
* read shadows

> [!quote] [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=3941&selection=69,0,79,104|📖 手册原文]]


`guest/host mask` 字段中设置为1的 bits, 表示这些bits "属于" host(我觉得意思是, kvm需要对这些bit设置，做一些模拟), 不能任由Guest 直接修改作用于硬件), 所以对于这些bit的 access:
* write(set): 这些bit设置的值与`read shadows` 不同，就`vm-exit`
* read: 从`read shadows` 获取

而`guest host mask` 设置为0的bits，表示这些"bit" 属于Guest(guest随便改，直接在hardware CRx中生效), 对于这些bit acess:
* write(set): 不会 `VM-exit`, 直接作用于硬件。
* read: 直接从硬件寄存器中获取。

> [!notion] 这两个字段的作用
> 让 `KVM` 控制Guest `CR0/CR4` 的某些bit的设置，这些bit的设置不会作用于 硬件而会交给hypervisor模拟，另外，Guest 读取这些值时，也不是从硬件读，而是从`read shadows`读取一个 "嘎嘎假" 的值。

# related

## 其他引用笔记

# TODO