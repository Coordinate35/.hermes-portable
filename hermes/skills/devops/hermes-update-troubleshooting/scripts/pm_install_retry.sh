#!/usr/bin/env bash
# 后台跑 hermes pm install，带重试 + 磁盘护栏；成功后顺手跑 pm doctor。
# 用法：复制到 ~/hermes_data/ 后 background=true + notify + persist_on_release 运行。
# 若卡在下载超时：先把包 curl 到 ~/.hermes/tools/fetch-<sha256>/ 再重跑本脚本
# （见 references/dependency-recovery.md）。
set -u
LOG=/home/coordinate35/hermes_data/pm_install.log
exec >>"$LOG" 2>&1
FREE_MIN_KB=$((1024 * 1024))
HERMES=/home/coordinate35/.local/bin/hermes
echo "=== pm install started $(date -Is) ==="
for i in 1 2 3 4 5 6; do
  free_kb=$(df --output=avail / | tail -1 | tr -d ' ')
  echo "--- attempt $i $(date -Is) free=${free_kb}KB ---"
  if [ "$free_kb" -lt "$FREE_MIN_KB" ]; then
    echo "ABORT: less than 1 GiB free"
    exit 2
  fi
  "$HERMES" pm install
  rc=$?
  echo "exit=$rc"
  if [ "$rc" -eq 0 ]; then
    echo "PM_INSTALL_OK $(date -Is)"
    "$HERMES" pm doctor 2>&1 | tail -25
    exit 0
  fi
  sleep 60
done
echo "PM_INSTALL_FAILED $(date -Is)"
exit 1
