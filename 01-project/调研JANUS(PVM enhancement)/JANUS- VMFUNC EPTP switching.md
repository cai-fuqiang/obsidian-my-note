---
created: 2026-09-23T15:46:19+08:00
modified: 2026-09-23T18:37:00+08:00
---
# background

$JANUS$ use `VMFUNC EPTP switching` hardware feature to switching $EPT_{L0} \Leftrightarrow EPT_{L1}$  in switcher.


# Goal

We unconditionally use `EPTP_switching` in L1 to switch EPTP. If the hardware does not support it, we emulate it in $L0$. 

# plan

This issue completes $VMFUNC$ detection in $L0$ and handles VMFUNC events from $L1$.

Based on the results in the test section, the current plan is to support only:

- Enable the CPUID `KVM_FEATURE_JANUS_HYPER` only on machines that support `VMFUNC`.
- Implement emulation of `VMFUNC EPTP switching` only in callbacks related to `EXIT_REASON_VMFUNC`.

# details

- Reimplement the `EXIT_REASON_VMFUNC` function; when it detects that the `host` supports `JANUS` (currently by detecting `tdpmmu`), emulate the `VMFUNC` functionality.
- For now, implement the emulation action as a dummy, only doing simple printing, for guest testing.

***
# test
## Testing the VMFUNC feature on my local E5 machine
### Test whether VMFUNC is supported (test result: supported)

```
crash> p vmcs_config.cpu_based_2nd_exec_ctrl && (1 << 14)
$4 = 1
```

### Test whether VMFUNC EPTP switching is supported

```
crash> p boot_cpu_data.vmx_capability
$18 =
 {51314943, 4294574078, 32767, 0, 0}
crash> p (51314943 - (1<<28))
$19 = -217120513
```
It can be seen that EPTP switching is not supported.

