#!/usr/bin/env bash
set -euo pipefail
PORT="${AIOIC_FRONTEND_PORT:-8099}"
cd "$(dirname "$0")"
echo "Stopping existing process on port ${PORT} if any..."
lsof -ti :"${PORT}" | xargs kill -9 2>/dev/null || true
echo "Restarting AIOICEngine Fusion Applications Frontend..."
python3 server.py --port "${PORT}"
