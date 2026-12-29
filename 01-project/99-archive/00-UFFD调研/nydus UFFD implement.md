---
share_link: https://share.note.sx/7x0f7hk2#eVVHDviMaUiQT5vHp5+7jA
share_updated: 2026-11-25T10:41:06+08:00
---
# 前言
传统的`uffd` 的使用往往是:
* 由`client` 端执行`mmap()`，将`mmap()`的区域执行`UFFDIO_REGISTER`
* `server`端执行对 该`uffd`描述符执行 `read()`, 从而获取uffd event
*  `server` 端接收uffd请求，找到要填充的内容，放到一块内存中，然后调用 `UFFDIO_COPY`, 内核态将该内存 在copy一份，作为最终client的映射FIX PF

```mermaid
sequenceDiagram
    participant C as Client (VMM)
    participant K as Linux Kernel
    participant S as Server (UFFD Handler)
    participant F as Snapshot File

    C->>K: mmap(MAP_PRIVATE | MAP_ANONYMOUS)
    K-->>C: 返回虚拟地址 HVA
    C->>K: userfaultfd()
    K-->>C: 返回 UFFD FD
    C->>K: UFFDIO_REGISTER (MISSING)
    C->>S: 通过 SCM_RIGHTS 传递 UFFD FD

    Note over C,S: 初始化完成

    C->>K: 访问 HVA，触发 Page Fault
    Note over C,K: Client 线程阻塞
    K-->>S: read(uffd) 获取 UFFD_EVENT_PAGEFAULT

    S->>F: 根据缺页地址获取快照数据
    F-->>S: 将数据加载到 Buffer

    S->>K: ioctl(UFFDIO_COPY, src, dst, len)

    Note over K: 分配新的物理页
    Note over K: copy_from_user() 复制数据
    Note over K: 建立 Client PTE 到物理页的映射

    K-->>C: 唤醒缺页线程
    K-->>S: UFFDIO_COPY 返回成功
    C->>K: 重新访问 HVA
    K-->>C: Page Fault Fixed
```

既然， 执行`UFFDIO_COPY` 需要内存`copy`, 是做不到共享的。

```mermaid
flowchart LR
    A[Snapshot File]
    B[Server Buffer]
    C[New Physical Page]
    D[Client PTE]

    A -->|Read| B
    B -->|UFFDIO_COPY| C
    D -->|Mapping| C

    style B fill:#3b82f622,stroke:#3b82f6
    style C fill:#f59e0b33,stroke:#d97706
```

> [!missing] 上图中每个client PTE都指向了属于自己的新创建的内存。

那怎么能做到缓存共享呢 ?

我认为有两种可行方式:
* 在原有 `UFFD` 框架上设计，继续让server端fix UFFD FAULT。但是需要让多个client共享 mmap fd. 目前能支持uffd的vma类型有:
	* anonymous  map
	* shmem map
	* hugetlb map
  现在看来可行的可以使用shmem map, 让所有的client 共享一个shmem 文件。**但是shmem 和 blob file pagecache==无法共享==，同理==无法==做到==zero copy==。** (个人认为)
* 如果要共享 `blob file pagecache`, 最直接的方式，是将 **client va range 直接==map到 blob file==!**。那问题是va range 到blob file的映射关系，只有nydus知道。所以需要nydus 将这个信息传递给VMM。

> [!note] 而 `joy-allen` 在PR<sup>1</sup> 中采用了第二种方式。
> `2026-11-19` 最近该issue 又在讨论，`lisasgoh` 提到他们让所有vm共用一个`shmem`, 但是我觉得这种实现最大的问题，是无法做到zero copy。

# nydus UFFD zero copy

* VM Pmem 的VA range，仍然每个VMM自行mmap(), 并通过`UFFD_REGISTER`注册
* 通过`socket()` 将 `uffd` 发送给nydusd。
* `nydusd` 通过`read()` uffd 获取 来自 client (MicroVM) 的 page fault event. 这些都和传统的UFFD处理类似。

下面是不同点:
* `nydusd` 查询元数据，获取到要读取的文件，文件偏移等信息。并将这些信息通过socket发送给 client (MicroVM)。
* client (MicroVM) 收到来自nydusd的信息后，执行mmap(, `MAP_FIXED`), 将触发page fault的区域内存直接映射到blob文件 ! 
* client (MicroVM) 调用`UFFDIO_WAKE` 调用，唤醒阻塞的 vcpu 线程。

```mermaid
sequenceDiagram
    participant C as Client (VMM)
    participant K as Linux Kernel
    participant S as Nydusd
    participant F as Blob File

    rect rgba(128,128,128,0.08)
        Note over C,S: 初始化阶段
        C->>K: mmap() 申请 Pmem VA Range
        C->>K: userfaultfd()
        K-->>C: UFFD FD
        C->>K: UFFDIO_REGISTER (MISSING)
        C->>S: Socket 传递 UFFD FD 和 VA Range
    end

    rect rgba(59,130,246,0.06)
        Note over C,S: 缺页处理阶段
        C->>K: vCPU 访问 Pmem
        Note over C,K: Page Fault, vCPU 阻塞
        K-->>S: read(uffd) 获取 Page Fault Event
        S->>S: 查询 Metadata
        S->>F: 定位 Blob File 和 Offset
        S->>S: 确保 Blob 数据就绪
        S-->>C: Socket 传递 Blob FD, Offset, Length
    end

    rect rgba(22,163,74,0.06)
        Note over C,S: Zero Copy 映射阶段
        C->>K: mmap(MAP_FIXED, Blob FD, Offset)
        Note over K: 替换原有匿名 VMA
        C->>K: UFFDIO_WAKE
        K-->>C: 唤醒 vCPU
        C->>K: vCPU 重新访问 Pmem
        K->>F: File-backed Page Fault
        F-->>K: Blob File Page Cache
        Note over K: 建立 PTE 映射
        K-->>C: Page Fault Fixed
    end
```
我们来画图，看下经过VMM重新映射后，vma的一些变更:
```mermaid
---
config:
  block:
    padding: 4
  themeVariables:
    fontSize: 13px
---
block-beta
    columns 8

    block:ANON:8
        columns 8
        H1["Anonymous VMA (UFFD MISSING)<br/>vm_file = NULL"]:8
        P0 P1 P2 P3 P4 P5 P6 P7
    end

    block:LEFT:3
        columns 3
        H2["Anon VMA + UFFD<br/>vm_file = NULL"]:3
        Q0["P0"] Q1["P1"] Q2["P2"]
    end

    block:MIDDLE:2
        columns 2
        H3["File VMA<br/>vm_file = blob"]:2
        Q3["P3"] Q4["P4"]
    end

    block:RIGHT:3
        columns 3
        H4["Anon VMA + UFFD<br/>vm_file = NULL"]:3
        Q5["P5"] Q6["P6"] Q7["P7"]
    end

    block:BLOB:8
        columns 8
        B0 B1 B2 B3 B4 B5 B6 B7
        H5["Blob Cache File"]:8
    end

    ANON --> MIDDLE
    Q3 --> B3
    Q4 --> B4

    classDef anon fill:#eaf2ff,stroke:#3b82f6,color:#2563eb
    classDef page fill:#dce4ef,stroke:#94a3b8,color:#111827
    classDef fault fill:#ffedd5,stroke:#d97706,color:#111827
    classDef file fill:#e6f5eb,stroke:#16a34a,color:#15803d
    classDef mapped fill:#bce8cc,stroke:#16a34a,color:#111827

    class ANON,LEFT,RIGHT,H1,H2,H4 anon
    class P0,P1,P2,P5,P6,P7 page
    class Q0,Q1,Q2,Q5,Q6,Q7 page
    class P3,P4 fault
    class MIDDLE,BLOB,H3,H5 file
    class B0,B1,B2,B5,B6,B7 file
    class Q3,Q4,B3,B4 mapped
```


此时，如果多个guest访问到一个blob数据块。

```mermaid
flowchart TB
    N[Nydusd Metadata Manager]

    subgraph VM1[MicroVM 1]
        A1[Pmem VA Range]
        P1[PTE]
        A1 --> P1
    end

    subgraph VM2[MicroVM 2]
        A2[Pmem VA Range]
        P2[PTE]
        A2 --> P2
    end

    subgraph VM3[MicroVM 3]
        A3[Pmem VA Range]
        P3[PTE]
        A3 --> P3
    end

    N -.->|Blob FD + Offset + Len| A1
    N -.->|Blob FD + Offset + Len| A2
    N -.->|Blob FD + Offset + Len| A3

    P1 --> B
    P2 --> B
    P3 --> B

    B[Shared Blob File Page Cache]
    F[Blob Cache File]

    F --> B

    style B fill:#16a34a22,stroke:#16a34a
    style N fill:#3b82f622,stroke:#3b82f6
```

> [!success] `AI` 画的`mermaid` 图，是真的漂亮。
# 参考链接
1. [feat(vmm): Introduce zero-copy userfaultfd backend for RAM](https://github.com/firecracker-microvm/firecracker/pull/5840)