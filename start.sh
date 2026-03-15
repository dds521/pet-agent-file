#!/usr/bin/env bash
# pet-agent-file 服务启动脚本
# 用法: ./start.sh [dev|prod]  默认 dev（带 --reload）

set -e

# 进入脚本所在目录（项目根）
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

# 可选：激活虚拟环境
if [ -d ".venv" ]; then
  # shellcheck source=/dev/null
  . .venv/bin/activate
elif [ -d "venv" ]; then
  # shellcheck source=/dev/null
  . venv/bin/activate
fi

# 应用入口与端口（可通过环境变量覆盖）
export PYTHONPATH="${PYTHONPATH:-$ROOT_DIR/src}:$ROOT_DIR/src"
HOST="${HOST:-0.0.0.0}"
PORT="${PORT:-8005}"
APP="${APP:-pet_agent_file.main:app}"

MODE="${1:-dev}"

if [ "$MODE" = "prod" ]; then
  echo "[pet-agent-file] 启动生产模式 (host=$HOST port=$PORT)"
  exec python -m uvicorn "$APP" --host "$HOST" --port "$PORT"
else
  echo "[pet-agent-file] 启动开发模式 (host=$HOST port=$PORT, --reload)"
  exec python -m uvicorn "$APP" --reload --host "$HOST" --port "$PORT"
fi
