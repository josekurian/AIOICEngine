#!/usr/bin/env bash
set -euo pipefail
BASE="${AIOIC_BASE_URL:-http://localhost:8099}"
pass=0; fail=0
check(){ name="$1"; path="$2"; if curl -fsS "$BASE$path" >/dev/null; then echo "PASS $name"; pass=$((pass+1)); else echo "FAIL $name"; fail=$((fail+1)); fi }
check health /health
check dashboard /api/dashboard/summary
check applications /api/fusion/applications
check modules /api/fusion/modules
check agents /api/agents
check workflows /api/workflows
check menu_check /api/testing/menu-check
curl -fsS -X POST "$BASE/api/agents/ERP-AGT-001/run" -H 'Content-Type: application/json' -d '{"mode":"MOCK"}' >/dev/null && echo "PASS agent_run" && pass=$((pass+1)) || { echo "FAIL agent_run"; fail=$((fail+1)); }
curl -fsS -X POST "$BASE/api/workflows/ERP-WF-001/run" -H 'Content-Type: application/json' -d '{"mode":"MOCK"}' >/dev/null && echo "PASS workflow_run" && pass=$((pass+1)) || { echo "FAIL workflow_run"; fail=$((fail+1)); }
echo "passed=$pass failed=$fail"
test "$fail" -eq 0
