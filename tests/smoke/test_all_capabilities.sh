#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
source "$PROJECT_DIR/.env" 2>/dev/null || true
URL="${MOCK_AIOIC_RUNTIME_URL:-http://127.0.0.1:8088/agent/aioic/run}"
RUN_WRITE_RISK_TESTS="${RUN_WRITE_RISK_TESTS:-false}"

if ! curl -sS --max-time 2 "$URL" >/dev/null 2>&1; then
  echo "Mock server may not be running. Start it in another terminal:"
  echo "  ./OICAutomation.sh mock-server"
fi

for payload in "$PROJECT_DIR"/tests/payloads/*.json; do
  code="$(basename "$payload" .json)"
  risk="$(jq -r '.riskLevel // "READ_ONLY"' "$payload")"
  if [[ "$risk" == "WRITE_RISK" && "$RUN_WRITE_RISK_TESTS" != "true" ]]; then
    echo "SKIP ${code} (${risk})"
    continue
  fi
  echo "TEST ${code}"
  response="$(curl -sS -X POST "$URL" -H 'Content-Type: application/json' --data-binary "@$payload")"
  echo "$response" | jq -e '.status' >/dev/null
  echo "$response" | jq -r '.summary'
done

echo "Smoke tests completed"
