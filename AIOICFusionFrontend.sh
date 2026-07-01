#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
case "${1:-help}" in
  check)
    python3 - <<'PY'
import json, pathlib
data=json.loads((pathlib.Path.cwd()/'Frontend/data/aioic_fusion_frontend_data.json').read_text())
assert len(data['applications'])==6
assert len(data['modules'])==119
assert len(data['agents'])==119
assert len(data['workflows'])==119
for a in data['agents']: assert a.get('systemPrompt')
print('OK: Fusion frontend data has 6 apps, 119 modules, 119 agents, 119 workflows, and prompts.')
PY
    ;;
  frontend|mock-server) cd "$ROOT/Frontend" && ./run_frontend.sh ;;
  restart) cd "$ROOT/Frontend" && ./restart_frontend.sh ;;
  run-tests) "$ROOT/tests/menu_and_api_smoke_tests.sh" ;;
  list-apps) python3 - <<'PY'
import json, pathlib
data=json.loads((pathlib.Path.cwd()/'Frontend/data/aioic_fusion_frontend_data.json').read_text())
for a in data['applications']: print(f"{a['code']}: {a['moduleCount']} modules")
PY
    ;;
  list-modules) python3 - <<'PY'
import json, pathlib
data=json.loads((pathlib.Path.cwd()/'Frontend/data/aioic_fusion_frontend_data.json').read_text())
for m in data['modules']: print(f"{m['application']} | {m['name']} | {m['agentId']} | {m['workflowId']}")
PY
    ;;
  *) echo "Commands: check, frontend, restart, run-tests, list-apps, list-modules" ;;
esac
