---
type: permanent
status: seed
category:
summary: Guest访问某些硬件资源不能直接从硬件访问，而是要经过hypervisor模拟，通过shadow字段，hypervisor可以把想要emulate的值写入shadow字段，guest 在不vm-exit的情况下，获取到该信息
created: 2026-09-24T16:34:56+08:00
modified: 2026-09-30T15:06:47+08:00
QA:
---

# summary

> [!summary]
> `= this.summary`

## 观点
$VMCS$中有很多shadow 字段，其往往让guest 访问某些资源时，直接从`shadow fileld`中获取，而非从硬件直接获取。

> [!faq] 为什么要搞shadow字段
> 如果没有`shadow`字段, 访问这些字段，就要经过hypervisor侧模拟，而shadow 字段达到的效果是, 既能让`Guest` 读取到host想暴露给Guest的值，又可以不vm-exit。

## 依据

### 文献笔记
* [[Guest Host Masks and Read Shadows for CR0&CR4 | read shadows (for CR0, CR4)]]

## 相关