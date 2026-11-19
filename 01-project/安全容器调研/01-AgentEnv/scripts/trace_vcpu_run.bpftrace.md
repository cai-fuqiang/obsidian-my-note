```cpp
#!/usr/bin/env bpftrace
BEGIN
{
    @start = nsecs;
    printf("Start tracing AENV memory cache and KVM_RUN\n");
}

/* 每500ms 统计 memory-blocks 磁盘占用 */
interval:ms:500
{
    system("size=$(du -sh /var/lib/aenv/image-cache/memory-blocks/ 2>/dev/null) && echo '[%llu ms] CACHE: ' \"$size\"",
           (nsecs - @start) / 1000000);
}

/* 捕获 vCPU 第一次执行 KVM_RUN */
tracepoint:syscalls:sys_enter_ioctl
/args->cmd == 0xae80/
{
    if (!@seen[pid, tid]) {
        @seen[pid, tid] = 1;

        printf("\n\n[%llu ms] KVM_RUN: pid=%d tid=%d comm=%s\n",
               (nsecs - @start) / 1000000,
               pid, tid, comm);
    }
}

END
{
    clear(@seen);
    clear(@start);
}
```

执行方式:
```sh
BPFTRACE_STRLEN=200 bpftrace --unsafe xxx.bpf
```
