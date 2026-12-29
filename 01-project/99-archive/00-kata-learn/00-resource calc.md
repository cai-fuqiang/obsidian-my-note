```cpp
config::load_config_from()
=> info!("get config path {}")
-  TomlConfig::load_from_file()
   => result = TomlConfig::load_raw_from_file()
      => drop_in::load()
         # 从base_cfg_file_path路径中读取配置文件数据 (字符串)
         => let base_toml_str = fs::read_to_string(base_cfg_file_path)?;
         # 将字符串转换为toml 数据结构
         -  let mut base_config: toml::Value =
            toml::from_str(&base_toml_str)
         # 将toml 类型转换(反序列化)成 TomlConfig, 需要看下这块rust语法
         -  let config: TomlConfig = base_config.try_into().map_err(std::io::Error::other)?
         # 反序列化完成后，就能通过 TomlConfig 的相关成员，访问到具体的配置了
    # In TomlConfig::load_from_file
    => config.adjust_config()
       => Hypervisor::adjust_config()
          # 遍历每一个hypervisor
          # 这里hypervisor 类型是一个字符串，例如 "dragonball"
          => for hypervisor in hypervsiors.iter()
              => plugin = get_hypervisor_plugin(hypervisor)
                 # 从 HYPERVISOR_PLUGINS 所在的hash表中，找到 某个hypervisor(例如"dragonball")
                 # 注册的 ConfigPlugin
                 => let hypervisors = HYPERVISOR_PLUGINS.lock().unwrap()
                 => hypervisors.get(name).cloned()
              # 找到该hypervisor对应的ConfigPlugin, 会继续调用 plugin.adjust_config()
              => plugin.ajdust_config()
                 # 对于dragball 来说，是DragonballConfig
                 # dragonball 需要满足 
                 # MAX_DRAONBALL_VCPUS >= default_maxvcpu >= default_vcpus
                 => if db.cpu_info.default_maxvcpus > default::MAX_DRAGONBALL_VCPUS
                    => db.cpu_info.default_maxvcpus = default::MAX_DRAGONBALL_VCPUS;
                 => if db.cpu_info.default_vcpus as u32 > db.cpu_info.default_maxvcpus
                    => db.cpu_info.default_vcpus = db.cpu_info.default_maxvcpus as f32
              # 调整各个配置, 这个是独立于hypervisor，相当于公共的调整规则。
              -  hv.cpu_info.adjust_config()
                 # 获取当前环境cpu数量(thread num)
                 => let cpus = num_cpus::get() as f32;
                 # 当maxvcpus 为0，或者default_maxvcpu > vcpus 时，将其赋值为 cpus(当前物理机的cpu
                 # 数量)
                 -  if self.default_maxvcpus == 0 || self.default_maxvcpus as f32 > cpus
                    => self.default_maxvcpus = cpus as u32;
                 -  if default_vcpus > 0.0 || self.default_vcpus > cpus
                    => self.default_vcpus = vcpus
                 # 如果default_vcpus 设置为0，则直接将default_vcpus设置为1
                 -  else if self.default_vcpus == 0.0
                    => self.deafult_vcpus = default::DEFAULT_GUEST_VCPUS as f32
                 -  if self.default_vcpus > self.default_maxvcpus as f32
                    => self.default_vcpus = self.default_maxvcpus as f32
              -  hv.memory_info.adjust_config()
       => Runtime::adjust_config()
       => Agent::adjust_config()
=> annotation.update_config_by_annotation()
   # 遍历各个annocation，我们这里只关注default_maxvcpus, 和default_vcpus
   => KATA_ANNO_CFG_HYPERVISOR_DEFAULT_MAX_VCPUS =>
      => hv.cpu_info.default_maxvcpus = r.unwrap_or_default()
   => KATA_ANNO_CFG_HYPERVISOR_DEFAULT_VCPUS =>
      => let num_cpus = num_cpus.unwrap_or_default()
      # 获取hypervisor侧的限制
      -- if num_cpus > get_hypervisor_plugin(hypervisor_name)
         # 直接返回错误
         => return Err("")
      -- else 
         => hw.cpu_info.default_vcpus = num_cpus;
# 走完上面的流程后，完成了对toml 默认配置文件的解析，以及annocation 的解析，但是还需要
# hypervisor 侧看下这个配置是否 是合法配置
# 例如annocation 可以让 default_vcpus > default_maxvcpus
=> toml_config.validate()
   => Hypervisor::validate()
      # 和上面adjust_config的流程一样，也是找到配置的hypervisor的 ConfigPlugin
      # 赋值给plugin 变量
      # 首先交给 hypervisor  走validate
      => plugin.validate(conf)
         # 还是只列举dragonball, 我们仅看 vcpu的
         ## 如果default_vcpu > 0 则需要满足default_vcpu <= MAX_DRAONBALL_VCPUS
         ## 另外，default_maxvcpu  <= MAX_DRAONBALL_VCPUS
         # 这里其实有个疑问, 如果annocation 中设置 default_vcpu < 0，该怎么办
         => if (db.cpu_info.default_vcpus > 0.0
             && db.cpu_info.default_vcpus as u32 > default::MAX_DRAONBALL_VCPUS)
            || db.cpu_info.default_maxvcpus > default::MAX_DRAONBALL_VCPUS
            => return Err()
      ...
      # 公共的validate流程
      => hv.cpu_info.validate()
         # 比较default_vcpus 和default_maxvcpus
         => if self.default_vcpus > self.defafult_maxvcpus as f32
            => return Err()
      => hv.memory_info.validate()
      ...
   => Runtime::validate()
   => Agent::validate()
```

# 在load_config_from 之前的流程

```cpp
try_init
=> config = config::load_config_with_path
   => config::load_config_from()
=> initial_size_manager = InitialSizeManager::new()
# 从CRI 中传递下来的，将其转换成 
# InitialSizeManager.resource.vcpu
# InitialSizeManager.resource.memory
=> initial_size_manager.supplement_from_annotations(&sandbox_config.annotations)
=> initial_size_manager.setup_config()
   # 只有 static_sandbox_resource_mgmt 路径会, 加入
   => if !config.runtime.static_sandbox_resource_mgmt
      => return Ok(())
   -- if self.resource.vcpu > 0.0 || self.resource.mem_mb
      => hv.cpu_info.default_vcpus = (hv.cpu_info.overhead_vcpus + self.resource.vcpu).
           max(1.0)
      => hv.memory_info.default_memory = hv.memory_info.overhead_memory + self.resource.mem_mb
      => hv.memory_info.default_maxmemory = 
           hv.memory_info.default_maxmemory.max(hv.memory_info.default_memory)
   -- hv.cpu_info.default_maxvcpus = hv.cpu_info.default_vcpus.ceil() as u32;
```


# 在容器加入时
```cpp
Container::create()
=> let resource = self.
          resource_manager.
          update_Linux_resource(
              &config.container_id,
              # 这里存储的是CNI传递下来的参数, 反序列化成linux_resources
              inner.linux_resources.as_ref(),
              ResourceUpdateOp::Add,
          )
      )
    # update_linux_resource
    => inner.update_linux_resource()
       => if !self.toml_config.runtime.static_sandbox_resource_mgmt
          #  得到 cpu 的配置
          \> linux_cpus = || -> Option<&LinuxCpu> { linux_resources.as_ref()?.cpu().as_ref() }();
             => self.update_container_cpu_resources()
                # 将LinuxCpu的信息转换成 LinuxContainerCpuResources
                => container_resources = LinuxContainerCpuResources::try_from(cpu)
                # 获取 container_cpu_resources 全局hash map
                => resources = self.container_cpu_resources.write().await;
                => match op
                   => ResourcesUpdateOp::Add => resources.insert(cid.to_owned, 
                                                           container_resources)
                   => ResourcesUpdateOp::Update =>
                      # 先将新的插入, 注意返回的 resource 是 old value
                      -- let resource = resources.insert(cid.to_owned, container_resources)
                      # 如果不设置 quota, 则可能调整cpuset，此时quota = -1（在上面 LinuxContainerCpuResources中
                      # 赋值的默认值; 此时，应该还原原来的值
                      -- if old_container_resource.quota > 0 && container_resource.quota() < 0
                         # 还原原来的值
                         -- resources.insert(cid.to_ownerd(), old_container_resource)
          # inner.update_cpu_resource()
          # 上面已经获取了所有的，容器resource(CPU)
          # 下面需要计算下，实际需要的cpu
          -- self.calc_cpu_resources()
             ## 这里不展开代码，简单说下怎么做的，首先在所有container的period中选择一个最大的
             ## 然后, 对于每个container 都这样计算 quota 和:
             ##   total_quota += quota *(max_period / period)
             ## 等total quota计算完了，在通过下面方式计算实际的quota_vcpu
             ## quota_vcpu = total_quota / max_period
             -- 计算quota_vcpu
             -- total_vcpu = quota_vcpu as f32 + self.default_vcpu;
          -- self.cpu_resouce.update_cpu_resources(cid, )
          -- self.memory_resource.update_mem_resources()
```


# 附录
## A.1 解释 `let linux_cpus = || -> Option<&LinuxCpu> { linux_resources.as_ref()?.cpu().as_ref() }()` 语法
```rust
let linux_cpus = || -> Option<&LinuxCpu> { linux_resources.as_ref()?.cpu().as_ref() }();
```

> [!question] 为什么这里一定要使用闭包?
> 主要是将 `linux_resources.as_ref()`==🔴?== 中的 `?` 封装到闭包函数内，避免因为 `linux_resources.as_ref()?` 的类型，和`inner.update_linux_resource() -> Result<Option<LinuxResources>> `  返回值冲突，所以这里用了闭包的方式。

***
分析下 `{}`的内容

> [!bug]  这里 `linux_resources` 已经是 `Option<&LinuxResources>` 了,  如果再执行`linux_resources.as_ref()` 则获取 `Option<&&LinuxResources>`, 即**==双重==引用**。。。 但实际上, 当其执行到 `linux_resources`

我们来逐字解释:
* `linux_resource.as_ref()` 类型为 ==🔴`Option<&&LinuxResources>`==
* `linux_resource.as_ref()?` 得到的数据类型是 `&&linux_resources`
* `linux_resources.as_ref()?.cpu()` 得到的数据类型是 `&Option<LinuxCpu>`
* `linux_resources.as_ref()?.cpu().as_ref()` 得到的类型是 `Option<&LinuxCpu>`

我们来做个实验:

[源码链接](https://github.com/cai-fuqiang/kernel_test/tree/master/rust_kata_LinuxResources_emulate)

最终的结论是:

**无论对 linux_resources 执行多少次的借用，其调用cpu(), ==得到的返回值都是 `&Option<LinuxCpu>`==**