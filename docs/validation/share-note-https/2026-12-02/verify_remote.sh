#!/bin/bash
set -euo pipefail
ssh -o BatchMode=yes root@39.107.100.184 'bash -s' <<'REMOTE'
set -euo pipefail
nginx -t
systemctl is-active --quiet nginx
systemctl is-enabled --quiet nginx
systemctl is-active --quiet certbot-ip-renew.timer
systemctl is-enabled --quiet certbot-ip-renew.timer
printf 'nginx and renewal timer: active/enabled\n'
health=$(docker inspect notesx-server --format '{{.State.Health.Status}}')
[ "$health" = healthy ]
printf 'container health: %s\n' "$health"
binding=$(docker port notesx-server 3000/tcp)
[ "$binding" = '127.0.0.1:3000' ]
printf 'backend binding: %s\n' "$binding"
base=$(docker inspect notesx-server --format '{{range .Config.Env}}{{println .}}{{end}}' | grep '^BASE_WEB_URL=')
[ "$base" = 'BASE_WEB_URL=https://39.107.100.184:3001' ]
printf '%s\n' "$base"
openssl x509 -in /etc/letsencrypt/live/39.107.100.184/fullchain.pem -checkend 86400 -noout
openssl x509 -in /etc/letsencrypt/live/39.107.100.184/fullchain.pem -noout -dates -ext subjectAltName
REMOTE
