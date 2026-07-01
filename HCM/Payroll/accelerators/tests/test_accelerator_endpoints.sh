#!/usr/bin/env bash
set -euo pipefail
TEST_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$TEST_DIR/.." && pwd)"
source "$ROOT_DIR/.env" 2>/dev/null || source "$ROOT_DIR/.env.sample"
mkdir -p "$ROOT_DIR/tests/results"
pass=0; fail=0; skip=0
for payload in "$ROOT_DIR/tests/payloads"/*.json; do
  name="$(basename "$payload" .json)"
  mode="$(grep -m1 '"mode"' "$payload" | sed -E 's/.*"mode"[[:space:]]*:[[:space:]]*"([^"]+)".*/\1/')"
  if [[ "$mode" != "ANALYZE_ONLY" && "$mode" != "SUGGEST_ACTION" && "${RUN_WRITE_RISK_TESTS:-false}" != "true" ]]; then echo "SKIP $name ($mode)"; skip=$((skip+1)); continue; fi
  echo "TEST $name"
  http_code=$(curl --max-time 15 -sS -o "$ROOT_DIR/tests/results/${name}.response.json" -w "%{http_code}" -X POST "$PAYROLL_AGENT_RUNTIME_URL" -H "Content-Type: application/json" --data-binary "@$payload" || true)
  if [[ "$http_code" == "200" ]] && python3 - <<PY
import json
d=json.load(open('$ROOT_DIR/tests/results/${name}.response.json'))
assert 'status' in d
assert 'summary' in d
PY
  then echo "PASS $name"; pass=$((pass+1))
  else echo "FAIL $name HTTP=$http_code"; cat "$ROOT_DIR/tests/results/${name}.response.json" || true; fail=$((fail+1)); fi
done
echo "{\"pass\":$pass,\"fail\":$fail,\"skip\":$skip}" > "$ROOT_DIR/tests/results/summary.json"
echo "Summary: pass=$pass fail=$fail skip=$skip"
[[ $fail -eq 0 ]]
