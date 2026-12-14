#!/usr/bin/env bash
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
