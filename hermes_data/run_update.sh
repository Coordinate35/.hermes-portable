#!/usr/bin/env bash
set -u
LOG=/home/coordinate35/hermes_data/update_manual.log
exec >>"$LOG" 2>&1
echo "=== update run started $(date -Is) ==="
for i in 1 2 3 4 5; do
  echo "--- attempt $i $(date -Is) ---"
  /home/coordinate35/.local/bin/hermes update --yes
  rc=$?
  echo "exit=$rc"
  if [ "$rc" -eq 0 ]; then
    echo "UPDATE_OK $(date -Is)"
    /home/coordinate35/.local/bin/hermes --version 2>&1 | head -3
    exit 0
  fi
  sleep 30
done
echo "UPDATE_FAILED_RETRIES_EXHAUSTED $(date -Is)"
exit 1
