# 编译安装kata

参考 链接 <sup>1</sup>

* go环境搭建
```
yum install golang
go env -w GOPROXY=https://mirrors.aliyun.com/goproxy/,direct
go version
```
* 其他软件包
	* cmake
* rust
	* `rustup target add x86_64-unknown-linux-musl`
* `mulsl-gcc`
	* `dnf install -y musl-gcc musl-libc-static musl-devel`
* `libseccomp-static`
# 参考链接

1. [Kata doc: Developer Guide](https://github.com/kata-containers/kata-containers/blob/main/docs/Developer-Guide.md)