#!/usr/bin/env bash
# install.sh - Pod 解压后跑一次
set -eo pipefail
cd "$(dirname "$0")"

BACKEND_DIR="backend"

echo "[install] step: start (backend_dir='${BACKEND_DIR}')"

_cd_backend() {
  if [ -n "$BACKEND_DIR" ] && [ -d "$BACKEND_DIR" ]; then
    cd "$BACKEND_DIR"
  fi
}

(
  _cd_backend
  if [ -f requirements.txt ]; then
    echo "[install] step: pip install (use ambient pip from /opt/venv on Pod) in $(pwd)"
    python3 -m pip install --no-cache-dir --trusted-host pypi.devops.xiaohongshu.com -i http://pypi.devops.xiaohongshu.com/simple/ -r requirements.txt 2>&1
  fi
)

echo "[install] done"
