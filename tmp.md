---
share_link: https://share.note.sx/119k8ihs#nUsROJcViB6crJk4kTXqig
share_updated: 2026-11-19T17:55:48+08:00
---
# 短期优化： 通过DAX 实现缓存共享+最大限度提升密度

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 25, "rankSpacing": 25, "curve": "linear"}}}%%
flowchart TB

    subgraph HOST["物理节点 Host"]
        direction TB

        subgraph CTRL["控制面 · containerd-shim-kata-v2"]
            direction LR
            CT["containerd"] --> RT["shimv2 runtime"]
            RT --> DB["Dragonball VMM"]
            RT -. hybrid-vsock .-> AG["kata-agent"]
        end

        subgraph DATA["MicroVM 数据面"]
            direction TB

            subgraph VM["Guest VM"]
                RAM["Guest RAM"]
                OS["Guest OS Rootfs"]
                MERGED["Container Rootfs"]
                OV["OverlayFS"]

                MERGED --> OV
                OV --> LOWER["lowerdir"]
                OV --> UPPER["upperdir / workdir"]

                OS --> OSEROFS["EROFS + DAX"]
                LOWER --> EROFS["EROFS + DAX"]
                UPPER --> EXT4["ext4 · RW"]

                RAM --> GM["Guest RAM Mapping"]
                OSEROFS --> PM0["virtio-pmem 0"]
                EROFS --> PM1["virtio-pmem 1"]
                EXT4 --> BLK["virtio-blk"]
            end

            subgraph VMM["Dragonball · Rust VMM"]
                MM["Guest Memory Manager"]
                PB0["Pmem Backend<br/>File mmap"]
                PB1["Pmem Backend<br/>UFFD + MAP_FIXED"]
                BB["virtio-blk Backend"]
            end

            GM --> MM
            PM0 --> PB0
            PM1 --> PB1
            BLK --> BB

            subgraph STORAGE["Host Storage"]
                MF["本地 memfile"]
                OSIMG["共享 OS EROFS Image"]
                NYDUS["nydusd<br/>UFFD Handler"]
                CACHE["共享 Blob Cache"]
                DISK["Sandbox 私有磁盘"]
                TEMPLATE["ext4 空盘模板"]

                NYDUS --> CACHE
                DISK ---|Reflink / CoW| TEMPLATE
            end

            MM --> MF
            PB0 -->|mmap| OSIMG
            PB1 <-->|UFFD| NYDUS
            BB --> DISK

            CACHE -. Lazy Load .-> S3["S3 · Remote Blob"]
        end

        CTRL ~~~ DATA
    end

    classDef mem fill:#fff3d6,stroke:#cfa85b,color:#624c23
    classDef os fill:#e2eefb,stroke:#729ac6,color:#233d58
    classDef ro fill:#eee5fa,stroke:#a28ac7,color:#503969
    classDef rw fill:#e0f1e5,stroke:#75a98a,color:#234a32

    class RAM,GM,MM,MF mem
    class OS,OSEROFS,PM0,PB0,OSIMG os
    class LOWER,EROFS,PM1,PB1,NYDUS,CACHE,S3 ro
    class UPPER,EXT4,BLK,BB,DISK,TEMPLATE rw

    style HOST fill:#f8fafc,stroke:#9caec3
    style CTRL fill:#eff4fa,stroke:#9caec3
    style VM fill:#f4f9f5,stroke:#9dbca7
    style VMM fill:#eaf0fa,stroke:#9caec3
    style STORAGE fill:#f8fafc,stroke:#9caec3
    style DATA fill:#ffffff,stroke:#9caec3
```

#  长期规划：支持可写层块增量和内存块增量，支持VM快照功能
以firecracker为例:

![[Pasted image 20261119175444.png]]

