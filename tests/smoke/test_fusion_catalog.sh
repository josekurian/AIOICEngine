#!/usr/bin/env bash
set -euo pipefail
PORT="${AIOIC_FUSION_PORT:-8105}"
BASE="http://127.0.0.1:$PORT"
pass=0; fail=0
check(){ name="$1"; shift; if "$@" >/tmp/aioic_fusion_test.out 2>/tmp/aioic_fusion_test.err; then echo "PASS $name"; pass=$((pass+1)); else echo "FAIL $name"; cat /tmp/aioic_fusion_test.err; fail=$((fail+1)); fi }
check health curl -fsS "$BASE/health"
check apps curl -fsS "$BASE/fusion/apps"
check modules curl -fsS "$BASE/fusion/modules"
check erp curl -fsS "$BASE/fusion/modules/ERP"
check scm curl -fsS "$BASE/fusion/modules/SCM"
check hcm curl -fsS "$BASE/fusion/modules/HCM"
check cx curl -fsS "$BASE/fusion/modules/CX"
check agent curl -fsS -X POST "$BASE/agent/fusion/ERP/accounting/run" -H 'Content-Type: application/json' -d '{"action":"VALIDATE_AND_SUMMARIZE"}'
check regression curl -fsS -X POST "$BASE/fusion/regression/run-all" -H 'Content-Type: application/json' -d '{}'
echo "passed=$pass failed=$fail"
test "$fail" -eq 0
