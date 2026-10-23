---
modified: 2026-09-30T15:06:03+08:00
---
> [!PDF|] [[325462-sdm-vol-1-2abcd-3abcd-4.pdf#page=3136&selection=11,0,14,108| 在 CR4.PCIDE = 1的情况下， mov to CR3 指令的原操作数 63 bit为1， 也会造成 指定的PCID 的tlb 被invalid(except global pages)]]
> > If CR4.PCIDE = 1 and bit 63 of the instruction’s source operand is 0, the instruction invalidates all TLB entries associated with the PCID specified in bits 11:0 of the instruction’s source operand except those for global pages. It also invalidates all entries in all paging-structure caches associated with that PCID. It is not required to invalidate entries in the TLBs and paging-structure caches that are associated with other PCIDs.
