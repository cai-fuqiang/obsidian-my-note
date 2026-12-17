# Share Note 上传失败诊断记录

日期、时区、运行标识：2026-12-02，Asia/Shanghai；`2026-12-02`。

目标与结论：检查 Share Note 1.5.5 向自建服务 `39.107.100.184:3000` 上传失败的服务器配置。实测证实两个独立问题：配置的 HTTPS 与服务端实际 HTTP 协议不匹配；通过 HTTP 到达服务后，当前 API key 被服务端以 401 拒绝。未执行笔记上传，也未请求或更换 API key。

源码：`obsidian-my-note`，分支 `main`，commit `cf069fb8d91460303f7c17d2e6586af8b4d6b0c1`，探测前工作区已有未提交修改。执行位置：macOS arm64，`/Users/wangfuqiang49/workspace/obsidian-my-note`。

前置条件：Share Note 插件版本 1.5.5。`data.json` 第 2 行配置 `server` 为 `https://39.107.100.184:3000`，第 4 行 API key 已设置（未记录密钥）；配置文件 SHA256 为 `51400d7ba7e7f9ef7683d72f8548365fd8ab1d869503f3a0d0da706669de4832`。插件 `main.js` 第 3177-3184 行生成鉴权头，第 3196-3203 行直接拼接 `settings.server + endpoint` 发出请求，第 3261-3267 行定义 `check-files` 请求。

| 编号 | 验证目标 | 方法/命令入口 | 预期结果 | 实际结果 | 日志/元数据 |
| --- | --- | --- | --- | --- | --- |
| 1 | 检查当前 HTTPS 地址的 TLS 连通性 | `curl --noproxy '*' -k -sS -o /dev/null -D - --connect-timeout 4 --max-time 10 https://39.107.100.184:3000/` | 若服务支持 HTTPS，应完成 TLS 握手 | 退出码 35：`SSL routines::packet length too long` | [日志](https-probe-20261202T034905414300Z-62ff09a2/output.log) / [元数据](https-probe-20261202T034905414300Z-62ff09a2/metadata.json) |
| 2 | 使用插件相同鉴权算法，通过 HTTP 空调用 `check-files` | `python3 docs/validation/share-note-upload/2026-12-02/probe_auth.py`；脚本从本地配置读取密钥，不打印密钥 | 有效密钥应返回 200；无效密钥应由服务端拒绝 | HTTP 401：`Invalid API key, please request a new one through the Settings page`；脚本以退出码 1 标记探测失败 | [日志](http-auth-probe-20261202T034905712803Z-3515b836/output.log) / [元数据](http-auth-probe-20261202T034905712803Z-3515b836/metadata.json) |

公共运行设置：直接访问目标 IP，禁用代理；未设置非敏感环境变量。两次均为单次网络探测，不是测试框架用例，passed/failed/ignored/skip/filtered out 计数不适用。HTTP 401 证明请求已到达 Share Note 应用并通过其鉴权检查，不代表上传功能验收通过。

失败与重试：HTTPS 探测失败表明当前协议配置不可用；随后仅改变传输协议为 HTTP，复用相同 UID/API key 做空文件列表鉴权探测，得到明确的 401。未进行修复或额外重试。

产物：`probe_auth.py` 复现脚本、两份原始日志及元数据。配置文件的修改前 SHA256 见上；未将 UID 的鉴权哈希、nonce 或 API key 写入日志。

未验证与后续：未使用新 API key 验证实际上传。建议先把 Server 改为 `http://39.107.100.184:3000`，再通过插件的 Connect plugin 从自建服务获取新 API key，最后重试上传。若后续启用 HTTPS，应使用正确配置 TLS 的域名/证书，而不是直接沿用当前纯 HTTP 端口。

复核：报告中的两个 attempt 与原始日志一一对应，链接均存在；本次只新增本诊断目录，没有修改插件配置或笔记内容。
