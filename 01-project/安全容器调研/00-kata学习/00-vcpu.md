# VcpuManager

| 成员         | 类型              | 作用          |
| ---------- | --------------- | ----------- |
| vcpu_infos | `Vec<VcpuInfo>` | 保存每个vcpu的信息 |
|            |                 |             |

# VcpuInfo
| 成员      | 类型                   | 作用                                        |
| ------- | -------------------- | ----------------------------------------- |
| vcpu    | `Option<Vcpu>`       |                                           |
| vcpu_fd | `Option<VcpuFd>`     | vcpu fd 相关成员，包括vcpufd 文件描述符，kvm_run 内存ptr |
| handle  | `Option<VcpuHandle>` | 和vcpu线程相关信息                               |
