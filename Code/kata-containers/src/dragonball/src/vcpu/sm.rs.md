# src/dragonball/src/vcpu/sm.rs

<!-- code-outline format=1 -->
## StateMachine · c9756346
- [dragonball::vcpu::sm::StateMachine](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L15-L81) <!-- co-type class --> ^co-756e55a091551284
  - [struct dragonball::vcpu::sm::StateMachine](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L15-L18) <!-- co-type struct --> <!-- co-inbox pending --> <!-- co-decl struct StateMachine 15 18 --> <!-- co-status draft --> ^co-905e3567b805261d
    <!-- co-detail -->
    `StateMachine` 主要有两个状态
    * 是否继续运行?
    * 运行啥?

    而 `function`成员决定运行哪个流程，而`end_state`是否继续运行。

    而状态机的转换，则是从一个`StateMachine` 切换到另一个`StateMachine`

    主要看`StateMachine::run()`
    ```rust
    while !sf.end_state {
       sf = sf(machine); // => this
    }
    ```
    `StateMachine`作为参数传入, 其生命周期伴随着`sf()`,  函数返回时，参数的 `machine` 被销毁，


    <!-- /co-detail -->
    - [dragonball::vcpu::sm::StateMachine.function](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L16) <!-- co-type block --> <!-- co-field StateMachine.function 16 16 --> <!-- co-datatype StateFn%20%3CT%3E --> ^co-3dbbb616af13c502
      <!-- co-detail -->
      <!-- co-relation https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fsrc%2Fvcpu%2Fsm.rs%23L16 https%3A%2F%2Fgithub.com%2Fcai%2Dfuqiang%2Fkata%2Dcontainers%2Fblob%2Fc975634675065148c74c17d10955929cfbaf54d1%2Fsrc%2Fdragonball%2Fsrc%2Fvcpu%2Fsm.rs%23L22 --> L16 内嵌 [[#^co-fbc020892dbe|StateFn <T>]] · State 的类型定义
      <!-- /co-detail -->
    - [dragonball::vcpu::sm::StateMachine.end_state](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L17) <!-- co-type block --> <!-- co-field StateMachine.end_state 17 17 --> <!-- co-datatype bool --> ^co-f17e60b04684b7cc
  - [dragonball::vcpu::sm::StateMachine::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L31-L36) 用于定义一个状态机的初始状态 <!-- co-type function --> ^co-24491e47c61b
    <!-- co-detail -->
    * `function`: 执行的具体方法
    * `end_state`: 
    <!-- /co-detail -->
  - [dragonball::vcpu::sm::StateMachine::next()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L43-L45) 进入下一个状态 <!-- co-type function --> ^co-cf742b9d98e8
    <!-- co-detail -->
    > [!note] 进入下一个状态，并不是退出整个状态机，所以执行 `StateMachine::new(， false)`进入下一个状态，并且`end_state = false`

    该函数常用于`StateFn<T>`类型的函数的返回值使用。
    <!-- /co-detail -->
    - [dragonball::vcpu::sm::StateMachine::new()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L44) <!-- co-type call --> [[#^co-24491e47c61b|函数定义]] ^co-b21757ea92f0
  - [dragonball::vcpu::sm::StateMachine::finish()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L53-L55) <!-- co-type function --> ^co-83d8a8e52f8e
  - [dragonball::vcpu::sm::StateMachine::run()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L64-L72) 开始运行状态机（或者说，将状态机初始化为一个状态开始运行) <!-- co-type function --> ^co-d1a700c972ed
    - [while !sf.end_state {}](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L68-L71) 状态机是一个状态循环，从一个状态到另一个状态，如果不指定整个壮态机结束就会一直运行 <!-- co-type block --> ^co-4cc69999933f
  - [<dragonball::vcpu::sm::StateMachine as Deref>::Target](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L77) <!-- co-type block --> ^co-14718bdfae49a538
  - [<dragonball::vcpu::sm::StateMachine as Deref>::deref()](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L78-L80) <!-- co-type function --> ^co-207bd70196081823

<!-- code-outline format=1 -->
## StateFn<T>
- [type dragonball::vcpu::sm::StateFn](https://github.com/cai-fuqiang/kata-containers/blob/c975634675065148c74c17d10955929cfbaf54d1/src/dragonball/src/vcpu/sm.rs#L22) `StateMachine<T>.function` 类型 <!-- co-type struct --> <!-- co-decl struct StateFn 22 22 --> ^co-fbc020892dbe
  <!-- co-detail -->
  首先 `StateFn<T>` 是一个函数类型的定义，其定义了返回值为`StateMachine<T>`，这也就意味着，`StateFn<T>`类型的函数定义
  <!-- /co-detail -->
