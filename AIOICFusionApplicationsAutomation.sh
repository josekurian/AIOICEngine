#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
PORT="${AIOIC_FUSION_PORT:-8105}"
CATALOG="$ROOT_DIR/config/fusion_applications_catalog.json"
case "${1:-help}" in
  check)
    CATALOG="$CATALOG" python3 - <<'PY'
import json, os
with open(os.environ['CATALOG']) as f: c=json.load(f)
print(f"OK: Fusion catalog has {c['total_modules']} modules across {len(c['applications'])} applications.")
PY
    ;;
  list-apps)
    CATALOG="$CATALOG" python3 - <<'PY'
import json, os
with open(os.environ['CATALOG']) as f: c=json.load(f)
for a,d in c['applications'].items():
    print(f"{a}: {sum(len(v) for v in d['groups'].values())} modules - {d['description']}")
PY
    ;;
  list-modules)
    CATALOG="$CATALOG" python3 - <<'PY'
import json, os
with open(os.environ['CATALOG']) as f: c=json.load(f)
for m in c['modules']:
    print(f"{m['application']} | {m['group']} | {m['module']} | {m['endpoint']}")
PY
    ;;
  mock-server)
    exec python3 "$ROOT_DIR/scripts/mock_fusion_applications_server.py"
    ;;
  run-module)
    app="${2:?application required}"; module="${3:?module slug required}"
    curl -sS -X POST "http://127.0.0.1:$PORT/agent/fusion/$app/$module/run" -H 'Content-Type: application/json' -d '{"action":"VALIDATE_AND_SUMMARIZE","payload":{"businessUnit":"Vision Operations"}}' | python3 -m json.tool
    ;;
  run-tests)
    bash "$ROOT_DIR/tests/smoke/test_fusion_catalog.sh"
    ;;
  help|*)
    echo "Commands: check | list-apps | list-modules | mock-server | run-module APP MODULE_SLUG | run-tests"
    ;;
esac
