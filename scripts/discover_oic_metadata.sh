#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../.env" 2>/dev/null || true
OUT_DIR="${PROJECT_HOME:-.}/metadata/oic"
mkdir -p "$OUT_DIR"

PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SCOPE="${DISCOVERY_SCOPE:-core}"

if [[ "$SCOPE" == "cx_phase1" || "${1:-}" == "cx_phase1" ]]; then
  "${PYTHON:-python3}" "$PROJECT_ROOT/scripts/discover_cx_phase1_metadata.py" --project-root "$PROJECT_ROOT"
  cp "$OUT_DIR/cx_phase1_discovery.json" "$OUT_DIR/discovery_sample.json"
  exit 0
fi

echo "Discovery placeholder. In TEST/PROD mode, call OIC Developer API for integrations, connections, lookups, packages, and schedules."
echo '{"integrations":[],"connections":[],"lookups":[],"packages":[]}' > "$OUT_DIR/discovery_sample.json"
