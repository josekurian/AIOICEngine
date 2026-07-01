#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PORT="${AIOIC_FRONTEND_PORT:-8099}"
echo "Starting AIOICEngine Frontend on http://localhost:${PORT}"
python3 "$SCRIPT_DIR/server/mock_api_server.py"
