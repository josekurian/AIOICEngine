#!/usr/bin/env bash
set -euo pipefail
PORT="${AIOIC_FRONTEND_PORT:-8099}"
cd "$(dirname "$0")"
echo "Starting AIOICEngine Fusion Applications Frontend on http://localhost:${PORT}/"
echo "Swagger UI: http://localhost:${PORT}/swagger/"
python3 server.py --port "${PORT}"
