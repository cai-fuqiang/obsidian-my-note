---
type: literature
status: reading
category: amd_spec
summary:
created: 2026-10-29T16:11:10+08:00
modified: 2026-09-04T13:33:33+08:00
QA:
---

# summary

> [!summary]
> `= this.summary`

# 引用

## CPUID Fn0000_0001_EBX
* **LocalApicId\[31:24\]**: **这是一个非常关键的字段，是拓扑关系建立过程中依赖的核心数据**. [[amd-sdm-1-5.pdf#page=1878&selection=29,31,30,21|📖这个8-bit数据 会在power-up 时，写入 local APIC physical ID register.]] [[amd-sdm-1-5.pdf#page=1878&selection=30,21,31,52|📖 最关键的是，这个字段包含了 coreID 和 processor ID]]

  在 `OSRR for AMD Family 17h` 中，提到
  > [!PDF|] [[AMD_55255_OSRR.pdf#page=37&selection=55,0,67,78|2.1.8.2.1.3 ApicId Enumeration Requirements ]]
    > > Each Core::X86::Apic::ApicId[ApicId] register is preset as follows:
    > > • ApicId\[6\] = Socket ID. 
    > > • ApicId\[5:4\] = Node ID. 
    > > • ApicId\[3\] = Logical CCX L3 complex ID 
    > > • ApicId\[2:0\]= (SMT) ? {LogicalCoreID\[1:0\],ThreadId} : {1'b0,LogicalCoreID\[1:0\]}

  但是这样, 似乎导致有多个位置可以获取 Node ID。另外，`ApicID[2:0]` 也很有意思，如果 SMT为假 ApicID低两位表示 logical Core ID, 但是如果 SMT 为真，则lApicID最低位为threadid，在向上取两位才是 LogicalCoreID, 这类似于一个层级关系, 从高地址到低地址排列，{socketID, Node ID, coreID, threadID}, 如果没有threadID，则把coreID，放到最低位。

* **LogicalProcessorCount\[23:16\]**:
	* CPUID Fn0000_0001_EDX\[HTT\] == 1: [[amd-sdm-1-5.pdf#page=1878&selection=40,10,41,39|📖 每个package中逻辑处理器的数量]]
	* CPUID Fn0000_0001_EDX\[HTT\] == 0: [[amd-sdm-1-5.pdf#page=1878&selection=45,14,46,8|📖 这这种情况下，该字段reserved]]

## CPUID Fn8000_0001_ECX\[TopologyExtensions\]

* **TopologyExtensions\[22\]**:  
	extend CPUID function detect bit. 表示支持 CPUID
	  * Fn8000_001D_EAX_x\[N:0\]
	  * Fn8000_001E_EDX
	    [[amd-sdm-1-5.pdf#page=1894&rect=49,114,553,148| SDM 链接]]
* **CmpLegacy\[1\]**: [[amd-sdm-1-5.pdf#page=1895&selection=112,0,112,33|📖Core multi-processing legacy mode.]] 用来在指示在legacy mode中，可以通过`LogicalProcessorCount`探测一个package中的logical processor的数量，不过已经被废弃。
##  Fn8000_001D_EAX_x\[N:0\]

cache相关先不关注
##  Fn8000_001E
###  Fn8000_001E.EBX
* **ThreadsPerComputeUnit\[bit 15:8\]**: [[amd-sdm-1-5.pdf#page=1914&selection=77,0,77,45|📖每个计算单元 Thread 数量]], [[amd-sdm-1-5.pdf#page=1914&selection=77,45,78,48|📖实际的每个core的thread数量为该字段+1]]
* **ComputeUnitId\[bit 7:0\]**: [[amd-sdm-1-5.pdf#page=1914&selection=89,0,90,65|📖 计算单元ID -- 文中的描述是，一个或多个实现了一个或多个 logical processor的 physical cores(换句话说，可能包含多个物理核)]]

  在链接\[1\] 中提到
  > A core consists of 1 or more threads. It does not matter whether the threads are SMT- or CMT-type threads. **AMDs nomenclature for a ==CMT== core is “==Compute Unit==”. The kernel always uses “core”.**

  看起来和 AMD CMT 技术有关，暂不关注.

###  Fn8000_001E.ECX
* **NodesPerProcessor\[10:8\]**: [[amd-sdm-1-5.pdf#page=1915&selection=26,0,27,18|📖 一个 package/socket中node的数量]], [[amd-sdm-1-5.pdf#page=1915&selection=27,19,27,70|📖 AMD SPEC 中往往把 die 称作 node]], [[amd-sdm-1-5.pdf#page=1915&selection=28,0,28,69|📖 另外, 如果N是该socket中present node number，则这个字段被赋值为 n - 1]], 也就是说:
	```
	N = NodePerProcessor + 1
	```
* **NodeId\[7:0\]**: [[amd-sdm-1-5.pdf#page=1915&selection=33,0,33,69|📖 该逻辑处理器所在的 node ID]], 需要注意的是, [[amd-sdm-1-5.pdf#page=1915&selection=33,71,34,35|📖 这个nodeID 在全局(across the system) 是唯一的]]

## Fn8000_0008.ECX
* **ApicIdSize\[15:12\]** : MNLP , 表示package/socket中 logical processor的最大数量, 见 [[#Extended Method]] 章节
* **NC\[7:0\]**: physical thread -1。表示该socket/package中实际的logical processor 数量
## Fn 8000_0026 - Extend CPU Topology

[[amd-sdm-1-5.pdf#page=1921&selection=13,0,15,74|📖 用作异构的topo？ 暂不关注]]


##  这些探测的值怎么结合使用?

[[amd-sdm-1-5.pdf#page=1895&selection=112,0,112,33|📖 SDM E.5 Multiple Processor Calculation]] 章节中提到了两种方式:
* Leagcy Mode
* Extended Method(Recommanded)

### Legacy Mode

CPUID 报告了下面的信息:
![[amd-sdm-1-5.pdf#page=1923&rect=76,355,406,425|📖]]
看下这些值的组合:

![[amd-sdm-1-5.pdf#page=1923&rect=43,171,553,258|📖]]
* 实际上 `{CmpLegacy, HTT}` 只有两个组合 `{0, 0}, {1, 1}`, 如果是 `{0, 0}` 的话，此时只有一个Logical processor

### Extended Method
首先介绍一个单词 MNLP(Max Number of Logical Processor), 这个表示一个package/socket中最大的logical processor的数量，根据前面介绍的Logical ProcessorID，其能直接确定 [[amd-sdm-1-5.pdf#page=1923&selection=0,46,0,57|📖 CPUID Fn 0000_0001_EBX[LocalApicId] 中 logical processID 所占用的最大bit]]

使用下面信息:
* CPUID Fn8000_0008_ECX\[ApicIdSize\[3:0\]\]:  package/socket中包含的 **最大的** logical processor 数量
* CPUID Fn8000_0008_ECX\[NC\]: package/socket中包含 present logical processor的数量

而 MNLP
如果`APicIdSize`(不为0)，则使用 扩展方法:
[[amd-sdm-1-5.pdf#page=1924&selection=26,0,26,47|📖MNLP = 2 raised to the power of ApicIdSize[3:0]]]
而如果`ApicIdSize[3:0]` 为0， 则使用传统方法，来获取 MNLP():
[[amd-sdm-1-5.pdf#page=1924&selection=21,0,24,8|📖MNLP = NC + 1]]
# related

## AMD upstream代码

我们先尽量忽略 `XTOPOLOGY feature` 代码:

```cpp
cpu_init_topology
=> parse_topology
=> memcpy(x86_topo_system.dom_shifts, tscan.dom_shifts,...);
=> 将所有的domain，根据dom_shifts 获取到dom_size
=> topo_set_ids
   => c->topo.pkg_id = topo_shift_apicid(apicid, TOPO_PKG_DOMAIN);
   => c->topo.die_id = topo_shift_apicid(apicid, TOPO_DIE_DOMAIN);
   => if (!early)
      \> c->topo.logical_pkg_id = topology_get_logical_id(apicid, TOPO_PKG_DOMAIN);
		c->topo.logical_die_id = topology_get_logical_id(apicid, TOPO_DIE_DOMAIN);
		c->topo.logical_core_id = topology_get_logical_id(apicid, TOPO_CORE_DOMAIN);
   # package relative core id
   => c->topo.core_id = (apicid & topo_domain_mask(TOPO_PKG_DOMAIN)) >>
		x86_topo_system.dom_shifts[TOPO_SMT_DOMAIN];
   # amd spec中没有die id的概念，这里记录了node id
   => c->topo.amd_node_id = tscan->amd_node_id
   => if (c->x86_vendor == X86_VENDOR_AMD)
      # 对于 AMD/Hygon 可能存在一个package中有多个node(die), 但是在 family 17h 之前的多节点处理
      # (DCM), APIC ID 中的core id是整个package 范围内的全局编号，所以，我们这里要将core_id修改为
      # relative to node(die)
      \> cpu_topology_fixup_amd
         => if (tscan->c->x86 < 0x17 && tscan->amd_nodes_per_pkg > 1)
		    \> c->topo.core_id %= 
				    tscan->dom_ncpus[TOPO_CORE_DOMAIN] / tscan->amd_nodes_per_pkg;

parse_topology
=> cpu_parse_topology_amd
   => tscan->amd_nodes_per_pkg = 1
   # 首先通过 Fn0000 0001.EBX.apicid 获取 initial_apicid
   => cpuid_leaf_reg(1, CPUID_EBX, &ebx);
   => c->topo.initial_apicid = ebx.apicid
   => parse_topology_amd(tscan)
      //首先通过 Fn8000_0008或者Fn8000_0026 (两者都是XTOPOLOGY) 获取到 SMT/CORE shift
      //则直接跳过8000_0008 , 否则还是通过8000_0008获取
      => if (!cpu_parse_topology_ext(tscan) && !parse_8000_0008(tscan))
         => return
      => if (parse_8000_001e(tscan))
         => cpuid_read(0x8000001e, &leaf);
         => if (!cpu_feature_enabled(X86_FEATURE_XTOPOLOGY))
            # 获取 ApicId
            \> tscan->c->topo.initial_apicid = leaf.ext_apic_id;
            # 只有在 family >= 0x17 才可能是 hyperthreads
            => if (tscan->c->x86 >= 0x17)
               \> unsigned int nthreads = leaf.core_nthreads + 1;
               # 更新SMI DOMAIN
               => topology_update_dom(tscan, TOPO_SMT_DOMAIN,
						    get_count_order(nthreads), nthreads);
	  # 更新 amd_node_id, 和 amd_nodes_per_pkg(这里的nodes 表示die)
	  => store_node(tscan, leaf.nnodes_per_socket + 1, leaf.node_id);
# 尝试通过 MSR 获取nodeid以及 MNLP	  
=> parse_fam10h_node_id()
   => rdmsrq(MSR_FAM10H_NODE_ID, nid.msr);
   => store_node(tscan, nid.nodes_per_pkg + 1, nid.node_id);


//parse_8000_0008 function
=> parse_8000_0008()
   => cpuid_leaf_reg(0x80000008, CPUID_ECX, &ecx);
   ## ApicIdSize
   => sft = ecx.apicid_coreid_len;
   # 如果该值为0，则需要从NC中获取MNLP
   => if (!sft)
      \> sft = get_count_order(ecx.cpu_nthreads + 1);
   # 通过8000_0008获取不到 SMT，只能通过
   => topology_update_dom(tscan, TOPO_SMT_DOMAIN, 0, 1);
   => topology_set_dom(tscan, TOPO_CORE_DOMAIN, sft, ecx.cpu_nthreads + 1);

```

OK, 我们总结下，如果我们不通过 `FEATURE_XTOPOLOGY` 获取topo的话，则通过下面途径获取信息:
* TOPO_SMT_DOMAIN:
	* shift: order(8000_001e.ecx.NodesPerProcessor)
	* ncpus: 8000_001e NodesPerProcesso
* TOPO_CORE_DOMAIN:
	* shift: 0x80000008.ecx.ApicIdSize
	* ncpus: 0x80000008.ecx.nc
* amd_node_id: 0x8000001e.ecx.NodeID
* amd_nodes_per_socket:0x8000001e.ecx.NodesPerProcessor


## hygon topo 2403-sp1代码
代码，我们忽略下，下面总结 `openeuler-2403-sp1`中topo相关的变量赋值:
* c->cpu_die_id = 0x8000001e.ecx.NodeID(和amd相同)
* c->cpu_core_id = 0x8000001e.ebx.ComputeUnitId(和AMD不同，AMD是自己通过APICID计算的, 不过两个值应该相同)
* c->logical_die_id: 虽然说计算方式不太一样，但是得出的结果应该是相同的
* `__max_die_per_package`

## 可提炼的永久笔记
- [ ]
## 其他引用笔记

# TODO

# 参考链接
1. [kernel doc: x86 Topology](https://docs.kernel.org/arch/x86/topology.html)