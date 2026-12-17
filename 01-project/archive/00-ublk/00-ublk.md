# 各个设备文件的作用

| 设备文件         | 作用                                                                |
| ------------ | ----------------------------------------------------------------- |
| ublk-control | 全局的控制文件，用来创建/删除 ublk 实例                                           |
| ublkbXX      | ublk实例文件，作为模拟设备的client端的前端访问接口，本质上是一个block device file            |
| ublkcXX      | ublk实例文件，作为模拟设备的server端的后端访问接口，其是一个字符设备文件，可以通过该文件获取client端发起的io请求 |
![[ublk_role_overflow.excalidraw|500]]