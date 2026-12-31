# src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs

<!-- code-outline format=1 -->
## create() · c9756346
- [virt_container::factory::template::Template::create()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L62-L84) [[#^co-07acadbc1fc7b039|函数定义]] <!-- co-type block --> <!-- co-definition-ref --> ^co-e45bdb491ab150b9

<!-- code-outline format=1 -->
## prepare_template_files() · c9756346
- [virt_container::factory::template::Template::prepare_template_files()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L127-L185) [[#^co-dae8c8a86e1e1815|函数定义]] <!-- co-type block --> <!-- co-definition-ref --> ^co-784d784ebf01473a

<!-- code-outline format=1 -->
## Template · c9756346
- [virt_container::factory::template::Template](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L35-L239) <!-- co-type class --> ^co-a7e208c576f83cd3
  - [struct virt_container::factory::template::Template](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L35-L38) <!-- co-type struct --> <!-- co-decl struct Template 35 38 --> ^co-bb7d0a848b1c263e
    - [virt_container::factory::template::Template.state_path](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L36) <!-- co-type block --> <!-- co-field Template.state_path 36 36 --> <!-- co-datatype PathBuf --> ^co-26f294e6e33e11a0
    - [virt_container::factory::template::Template.config](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L37) <!-- co-type block --> <!-- co-field Template.config 37 37 --> <!-- co-datatype VmConfig --> ^co-3eedac9a830a904f
  - [virt_container::factory::template::Template::fetch()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L49-L58) 如果`template_path`存在，根据 `{config,template_path}` 实例化 `Template` 结构, 然后返回。 <!-- co-type function --> <!-- co-status draft --> ^co-b1e64406d00e0509
    <!-- co-detail -->


    > [!todo] 了解下`Box`类型的 用法
    <!-- /co-detail -->
  - [virt_container::factory::template::Template::load_vm_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L87-L94) <!-- co-type function --> ^co-789b17ff7dd9782b
  - [virt_container::factory::template::Template::device_state_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L116-L118) <!-- co-type function --> ^co-62205e53968e1e16
  - [virt_container::factory::template::Template::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L42-L47) <!-- co-type function --> ^co-9a4c7ad81927
  - [virt_container::factory::template::Template::create()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L62-L84) <!-- co-style default square-function --> <!-- co-type function --> <!-- co-group co-845d5c3a092d4ede --> ^co-07acadbc1fc7b039
    - [virt_container::factory::template::Template::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L67) <!-- co-type call --> [[#^co-9a4c7ad81927|函数定义]] ^co-c243307bab83
    - [if t.template_vm_exists()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L69-L74) 判断模版是否存在，如果存在报错 <!-- co-type flow --> <!-- co-status done --> ^co-668aac262511
      - [virt_container::factory::template::Template::template_vm_exists()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L69) <!-- co-type call --> [[#^co-1fc2666f2381|函数定义]] ^co-343703ead12a
    - [virt_container::factory::template::Template::prepare_template_files()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L76) <!-- co-type call --> [[#^co-dae8c8a86e1e1815|函数定义]] ^co-f04a61665973
    - [virt_container::factory::template::Template::save_to_template()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L78) <!-- co-type call --> [[#^co-442015327d89|函数定义]] ^co-aa31dd5889b8
    - [virt_container::factory::template::Template::save_vm_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L81) <!-- co-type call --> [[#^co-write-config|函数定义]] ^co-call-write-config
  - [virt_container::factory::template::Template::save_vm_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L96-L102) 将用于匹配模板的配置写入模板目录。 <!-- co-type function --> ^co-write-config
    - [virt_container::factory::vm_config_value()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L98) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/mod.rs#^co-3d99073035ce|函数定义]] ^co-call-config-value
  - [virt_container::factory::template::Template::template_vm_exists()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L104-L110) <!-- co-type function --> ^co-1fc2666f2381
    - [if (!memory_path() || !self.device_state_path()).exists() return false](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L105-L107) 如果`memory`  或者 `state` 不存在返回false <!-- co-type flow --> ^co-97a237a95fdb
      - [virt_container::factory::template::Template::memory_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L105) <!-- co-type call --> [[#^co-66e180aa9ffc|函数定义]] ^co-ec9819615ef4
    - [self.config_path().is_none_or(|path| path.exists())](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L109) 我们这里仅关心`dragonball`, `dragonball`直接返回 true <!-- co-type block --> <!-- co-status draft --> ^co-16a26e78216f
      <!-- co-detail -->
      该行代码语法解析如下:
      * `self.config_path` 返回 `Option<PathBuf>`所以可能时None。
      * `is_none_or()` 是`Option<T>`的一个方法 :
        + 如果是 `None`, 返回true
        + 如果不是 `None`, 把 `path` 交给后面的闭包执行
      * `|path| path.exists()`: 是一个闭包
        path为第一个参数，也就是 `is_none_or()`传递过来的第一个参数，而 `path.exists()`的返回值作为最终`is_none_or()`的返回值

      > [!todo] 待整理 `Option<T>`的细节

      <!-- /co-detail -->
    - [virt_container::factory::template::Template::config_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L109) <!-- co-type call --> [[#^co-bdc513647a77|函数定义]] ^co-9336a737af23
  - [virt_container::factory::template::Template::memory_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L112-L114) <!-- co-type function --> ^co-66e180aa9ffc
    - [L113](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L113) 💬 相当于在 `state_path`上, 增加`memory`路径
  - [virt_container::factory::template::Template::config_path()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L120-L125) 对于dragonball 直接返回None <!-- co-type function --> ^co-bdc513647a77
    - [match self.config.hypervisor_name.as_str()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L121-L124) 根据`hypervisor`的种类 决定要不要判断 `config.json` <!-- co-type flow --> <!-- co-status question --> ^co-bd245c0d1b8e
      <!-- co-detail -->
      目前只有`cloud_hypervisor` 需要验证`config.json`

      > [!question] 但是我测试dragonball 模版中同样有 `config.json`文件，难道dragonball不需要么

      > [!bug] 这里感觉是BUG


      <!-- /co-detail -->
  - [virt_container::factory::template::Template::prepare_template_files()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L127-L185) 创建 `template_files`,  （主要是创建 `memory` template file) <!-- co-type function --> <!-- co-group co-4ea11422419b4880 --> <!-- co-status done --> ^co-dae8c8a86e1e1815
    <!-- co-detail -->
    步骤大概如下:
    1. 计算所有的模版文件的总大小
    2. 将`state_file`挂载`tmpfs`, 大小为1步骤计算得出的值
    3. 创建`memory` file, 并调整大小为 `default_memory`
    <!-- /co-detail -->
    - [L147](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L147) 💬 当前代码中为8M
    - [if !self.state_path.exists()  return ERR](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L132-L138) 如果`state_path`不存在，则直接报错 <!-- co-type flow --> ^co-0fd14ac9658b
      <!-- co-detail -->
      `state_path` 为template的dir路径。例如:

      `configuration.toml`中定义:
      ```toml
      [hypervisor.dragonball.factory]
      enable_template = true
      template_pool = "/run/vc/vm/template-pool"
      ```

      那么这里`state_path`可能为
      ```
       /run/vc/vm/template-pool/vm-2587ca64045a49eeda7fcf8dd8906305c424a95740f2f685ffdb0ae95eea06a6
      ```
      <!-- /co-detail -->
    - [opt = format!{!"size={}M", defaut_memory + template_size)](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L144-L148) 为后续的`mount()`函数准备 `opt` 参数（`size=xxx`) <!-- co-type block --> ^co-45d35afc0cd7
      <!-- co-detail -->
      这里将 `default_memory`和宏定义`TEMPLATE_DEVICE_STATE_SIZE_MB`相加，而`config.json`大小没有计算在内。我创建了一个`2C,2G`规格的模版，模版目录中文件占用如下:
      ```
      [root@A06-R08-I134-69-91TYB72 vm-2587ca64045a49eeda7fcf8dd8906305c424a95740f2f685ffdb0ae95eea06a6]# ls -lh
      total 2.1G
      -rw-r----- 1 root root 2.0G Dec 29 11:30 memory
      -rw-r----- 1 root root  42K Dec 29 11:30 state
      -rw-r----- 1 root root 4.3K Dec 29 11:30 vm_config.json

      [root@A06-R08-I134-69-91TYB72 vm-2587ca64045a49eeda7fcf8dd8906305c424a95740f2f685ffdb0ae95eea06a6]# du -h memory
      2.0G	memory
      [root@A06-R08-I134-69-91TYB72 vm-2587ca64045a49eeda7fcf8dd8906305c424a95740f2f685ffdb0ae95eea06a6]# du -h state
      44K	state
      [root@A06-R08-I134-69-91TYB72 vm-2587ca64045a49eeda7fcf8dd8906305c424a95740f2f685ffdb0ae95eea06a6]# du -h vm_config.json
      8.0K	vm_config.json
      ```
      和前两个比确实有点小
      <!-- /co-detail -->
    - [mount("tmpfs", state_path, "size=xxxM")](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L149-L155) 将`state_path`路径挂载`tmpfs`, 大小为 上一行定义的 `opts` <!-- co-type block --> ^co-54f1a09c1c93
    - [if !self.state_path.is_dir() return ERR](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L159-L164) 这里我没看懂为什么要判断，`mount()`后的 `state_path`是否是dir，来验证mount 是否成功？ <!-- co-type flow --> <!-- co-status question --> ^co-b91eb9131171
      <!-- co-detail -->
      > [!question] 这是什么原理
      <!-- /co-detail -->
    - [create(&memory_file) && set memory_file size](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L167-L182) <!-- co-type block --> ^co-67719c858719
      - [let memory_size_bytes = default_memory](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L170-L172) 将default_memory 由MIB转换为 bytes <!-- co-type flow --> <!-- co-status draft --> ^co-fa9e65afced9
        <!-- co-detail -->
        `defaut_memory`单位是 `MIB`
        而171行，用`check_mul(MIB)`将其转换为 byte

        另外还有两个地方需要关注:
        * `checked_mul()`是针对整形的一个方法，可以安全检测相乘后的值是否溢出。返回值是 `Option<T>`， 如果发生溢出，则返回`None`
        * `ok_or_else(f)`: 
          + 输入: `Option<T>`
          + 返回: `Result<T, E>`：
            + `Option<T> != None`: 返回 `Ok(f)`
            + `Option<T> == None`: 返回 `Err(f())`, (调用里面的闭包表达式)

        > [!todo] 待整理`checked_xxx`和 `Option<T>`的相关方法
        <!-- /co-detail -->
      - [if !memory_file.exists() reterurn Err()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L176-L182) 通过判断memory_file是否存在，来判断是否创建成功 <!-- co-type flow --> ^co-358c43b22861
  - [virt_container::factory::template::Template::prepare_vm_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L188-L197) 为 `VmConfig` 数据结构 <!-- co-type function --> ^co-435925e4ca8e
    <!-- co-detail -->
    **作用详述**
    `hypervisor_config.vm_template`中的成员赋值

    **参数**
    `prepare_vm_config(true)`中的true表示 `boot_to_be_template`，即本次启动的目的是否是制作 template(true), 或者从template中恢复(false)。
    <!-- /co-detail -->
    - [L191](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L191) 💬 不是打模版，就是从模版恢复
  - [virt_container::factory::template::Template::save_to_template()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L199-L238) <!-- co-type function --> ^co-442015327d89
    - [virt_container::factory::template::Template::prepare_vm_config()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L200) <!-- co-type call --> [[#^co-435925e4ca8e|函数定义]] ^co-6e56c2a8fc69
      <!-- co-detail -->


      <!-- /co-detail -->
    - [virt_container::factory::vm::TemplateVm::new_vm()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L201) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-917fa28569da|函数定义]] ^co-d46397e09981
    - [`vm.disconnect()`&&`vm.pause()` && `vm.save()`](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L206-L222) 创建虚拟机后, 先将 `vsock`断连，在做 `vm.pause()`和`vm.save()` <!-- co-type flow --> ^co-02d72cfbf586
      <!-- co-detail -->
      断连的目的很简单，**让`save()`终点和`resume()`起点处于同一种状态, 即对于`agent`来说，是 ==disconnect== 状态**。

      <!-- /co-detail -->
      - [等待guest agent vsock断连完成](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L217) 睡眠一段时间等待 Guest vsock cleanup 结束; <!-- co-type block --> ^co-a58dfecc7a71
        <!-- co-detail -->
        `VMM` 执行 `vm.disconnect()` 可以让host侧的`vsock()`, 状态处于 cleanup。但是，我们最终是要确保Guest 的 `vsock()` 也完成`cleanup()`, 这样可以避免在快照恢复后，Guest 仍然会走一些 `cleanup()` 的流程。

        但是这里没有什么好的方法，仅仅是通过 `sleep(2s)`解决

        > [!todo] 查看有没有什么好的方法，可以让 host准确知道`2s`后，guest vsock cleanup 是否完成。如果没有完成，直接返回错误。
        <!-- /co-detail -->
      - [virt_container::factory::vm::TemplateVm::pause()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L219) 暂停虚拟机 <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-90e37e6aaa829925|函数定义]] ^co-18c00d3169e7
      - [virt_container::factory::vm::TemplateVm::save()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L220) <!-- co-type call --> [[Code/kata-containers/src/runtime-rs/crates/runtimes/virt_container/src/factory/vm.rs#^co-046a15a280eb|函数定义]] ^co-ad59fb11c9dc
    - [vm.teardown()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/runtime-rs/crates/runtimes/virt_container/src/factory/template.rs#L224) 保存完template 所有信息，销毁该虚拟机。 <!-- co-type flow --> ^co-3536a7fd26f6
kata_types::config::hypervisor::[[Code/kata-containers/src/libs/kata-types/src/config/hypervisor/mod.rs#^co-209e6e1c5a7ba838|VmTemplateInfo]]