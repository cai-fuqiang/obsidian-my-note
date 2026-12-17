# Share Note HTTPS 配置与验收

日期：2026-12-02（Asia/Shanghai）。目标服务器：`39.107.100.184`，Alibaba Cloud Linux 3。

## 已修改

- `/root/docker-compose.yaml`：Share Note 的 3000 端口从所有网卡改为仅绑定 `127.0.0.1`，公网 HTTP 3000 已关闭。
- `/root/.env`：`BASE_WEB_URL=https://39.107.100.184:3001`。
- `/etc/nginx/conf.d/notes.conf`：新增 HTTPS 3001 反向代理；为 80 端口增加 ACME webroot 验证路径，并将服务器级 301 改为 `location /` 内的跳转，避免验证请求进入 443 的 Basic Auth。
- 原有 443 静态知识库配置保留，Nginx 已启动；未修改其静态内容和认证配置。
- 本机 `.obsidian/plugins/share-note/data.json`：Server 改为 `https://39.107.100.184:3001`。
- 修改前备份：`root@39.107.100.184:/root/sharenote-https-backup-20261202-130614`。

## 证书

使用现有 Let’s Encrypt IP 证书，SAN 为 `IP Address:39.107.100.184`。原证书已于 2026-08-04 过期；修复 webroot 验证后已真实续期成功。新证书有效期为 2026-12-02 至 2026-12-08。`certbot-ip-renew.timer` 为 active/enabled，Nginx 为 active/enabled。

## 验证

| 验证项 | 实际结果 | 证据 |
| --- | --- | --- |
| 本机插件地址、HTTPS API 鉴权、生成 URL、旧笔记密文、公网 3000 | API 200 且 `success=true`；生成 URL 使用 HTTPS 3001；旧笔记返回密文；公网 3000 连接被拒绝 | [日志](local-https-20261202T051122822144Z-f3380442/output.log) / [元数据](local-https-20261202T051122822144Z-f3380442/metadata.json) |
| 远端 Nginx、容器健康、端口绑定、BASE_WEB_URL、证书和续期定时器 | Nginx 配置通过；容器 healthy；3000 仅绑定 127.0.0.1；证书有效；定时器启用 | [日志](remote-config-20261202T051123271504Z-ca9142b9/output.log) / [元数据](remote-config-20261202T051123271504Z-ca9142b9/metadata.json) |
| 原加密链接改为 HTTPS 3001 后的浏览器解密 | `isSecureContext=true`，`crypto.subtle=object`，无解密错误，页面标题及“拓扑示意”正常显示 | [结果](browser-verification.json) |
| 原有 443 静态知识库 | HTTPS 证书有效，未认证请求返回预期 Basic Auth 401 | 外部 `curl https://39.107.100.184/` 实测 |

未执行 Obsidian UI 的完整重新上传；已使用插件相同鉴权算法完成真实 API 请求。重载 Share Note 插件或重启 Obsidian 后重新分享，可将笔记 frontmatter 中旧的 HTTP 3000 链接更新为 HTTPS 3001。
