#!/usr/bin/env bash
# 后台跑 hermes update，带重试（channel 读取间歇性 RST 时需要）。
# 用法：复制到 ~/hermes_data/ 后 background=true + notify + persist_on_release 运行。
# 注意：exit 0 ≠ 依赖已装好——跑完必须再查 update.log 有没有
# "Update follow-up 'dependencies' did not finish"（见 SKILL.md 第二阶段）。
set -u
LOG=/home/coordinate35/hermes_data/update_manual.log
HERMES=/home/coordinate35/.local/bin/hermes
exec >>"$LOG" 2>&1
echo "=== update run started $(date -Is) ==="
for i in 1 2 3 4 5; do
  echo "--- attempt $i $(date -Is) ---"
  "$HERMES" update --yes
  rc=$?
  echo "exit=$rc"
  if [ "$rc" -eq 0 ]; then
    echo "UPDATE_OK $(date -Is)"
    "$HERMES" --version 2>&1 | head -3
    exit 0
  fi
  sleep 30
done
echo "UPDATE_FAILED_RETRIES_EXHAUSTED $(date -Is)"
exit 1
