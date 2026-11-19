```
#!/usr/bin/env bpftrace

BEGIN
{
    @start = nsecs;
    printf("Tracing KVM HVA fault-in...\n");
}

kprobe:hva_to_pfn
{
    @ts[tid] = nsecs;
    @write[tid] = arg4 & 1;
}

kretprobe:hva_to_pfn
/@ts[tid]/
{
    $delta = nsecs - @ts[tid];
    $pfn = (uint64)retval;

    @us = sum($delta / 1000);
    @time_all = sum($delta / 1000);

    if (($pfn >> 52) == 0) {
        @size_kb = sum(4);
        @fault = count();

        @size_all_kb = sum(4);
        @fault_all = count();

        if (@write[tid]) {
            @write_all_kb = sum(4);
            @write_kb = sum(4);
        } else {
            @read_all_kb = sum(4);
            @read_kb = sum(4);
        }
    }

    delete(@ts[tid]);
    delete(@write[tid]);
}

interval:s:1
{
    printf("\n========== [%llu ms] ==========\n",
           (nsecs - @start) / 1000000);

    print(@fault);
    print(@size_kb);
    print(@read_kb);
    print(@write_kb);
    print(@us);

    printf("-------- TOTAL --------\n");

    print(@fault_all);
    print(@size_all_kb);
    print(@read_all_kb);
    print(@write_all_kb);
    print(@time_all);

    clear(@fault);
    clear(@size_kb);
    clear(@read_kb);
    clear(@write_kb);
    clear(@us);
}

```