---
type: literature
status: reading
category: AMD spec
summary:
created: 2026-10-27T15:59:59+08:00
modified: 2026-09-04T13:33:33+08:00
QA:
share_link: https://share.note.sx/w0yjaxah#UaVWVzPgZOEG5LEHAevd+A
share_updated: 2026-10-30T21:07:18+08:00
---

# summary

> [!summary]
> `= this.summary`

# 引用

## overflow

[[amd-sdm-1-5.pdf#page=1027&selection=54,0,56,8 |physical APIC ID table用于 hardware 根据该表通过 dest GUEST physical APIC ID 找到dest vAPIC backing page 以及 Host physical  APIC ID]]，用来实现处理器见投递virtual interrupt (IPI)

## layout
![[Drawing 2026-10-27 16.08.38.excalidraw|900]]
`VMCB.physical APIC table potiner` 指向 `physical APIC ID tables`,  可以通过`VMCS.APIC_PHYISCAL_MAX_INDEX` 来规定当前entry的 `max index`(而其index 本身有个最大值: 254)。每个entry有四个字段:
* V: Vaild bit。用来指示整个entry 内容是否有效
* IR: IsRunning。用来指示当前VCPU正在某个physical core上运行
* Backing Page Pointer: vAPIC Backing Page
* Host Physical APIC ID: 该VCPU正在运行的physical core的 physical apic id

***

在delivery IPI 时（to another GPU core)。需要通过V/IR bit value，触发不同的路径:
* [[amd-sdm-1-5.pdf#page=1032&selection=37,0,37,62|📖V bit 值 为0, 直接出发vm-exit]]
* [[amd-sdm-1-5.pdf#page=1033&selection=19,0,29,39|📖如果是valid]]
	* atomic set destition vAPIC backing page中的IRR（根据Backing Page Pointer 获取 vAPIC backing page)
	* 如果IsRunning 被设置，则向目标cpu 发送doorball message(根据Host Physical APIC ID 获取目标cpu)
# related

## 可提炼的永久笔记
- [ ]
## 其他引用笔记

# TODO