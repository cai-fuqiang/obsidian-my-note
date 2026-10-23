---
created: 2026-09-23T16:12:18+08:00
modified: 2026-09-30T15:06:40+08:00
---

| vmcs_config fileld      | Desc |
| ----------------------- | ---- |
| basic                   |      |
| pin_based_exec_ctrl     |      |
| cpu_based_exec_ctrl     |      |
| cpu_based_2nd_exec_ctrl |      |
| cpu_based_3rd_exec_ctrl |      |
| vmexit_ctrl             |      |
| vmentry_ctrl            |      |
| misc                    |      |
|                         |      |

# vmcs_config 初始化
```
setup_vmcs_config
=> _pin_based_exec_control = 0;
=> 
```


`MSR_IA32_VMX_PROCBASED_CTLS`