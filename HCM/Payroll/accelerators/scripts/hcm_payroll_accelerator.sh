#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
if [[ -f "$ROOT_DIR/.env" ]]; then source "$ROOT_DIR/.env"; elif [[ -f "$ROOT_DIR/.env.sample" ]]; then source "$ROOT_DIR/.env.sample"; fi

need() { command -v "$1" >/dev/null 2>&1 || { echo "Missing required command: $1" >&2; exit 1; }; }
usage() {
  cat <<'USAGE'
Usage: ./scripts/hcm_payroll_accelerator.sh <command> [args]
  check
  list
  scaffold <CODE> <recipe|accelerator|technical-accelerator|business-accelerator> <Name...>
  mock-server
  generate-postman
  import-package <file.par>
  import-all-packages
  activate-package-integrations
  configure-resources
  run-usecase <payload-name|file>
  run-all-usecases
  run-tests
USAGE
}
resolve_payload() {
  local name="$1"
  [[ -f "$name" ]] && { echo "$name"; return 0; }
  [[ -f "$ROOT_DIR/payloads/${name}.json" ]] && { echo "$ROOT_DIR/payloads/${name}.json"; return 0; }
  [[ -f "$ROOT_DIR/tests/payloads/${name}.json" ]] && { echo "$ROOT_DIR/tests/payloads/${name}.json"; return 0; }
  echo "Payload not found: $name" >&2; return 1
}
run_usecase() {
  local payload_file; payload_file="$(resolve_payload "$1")"
  local risk_mode; risk_mode="$(grep -m1 '"mode"' "$payload_file" | sed -E 's/.*"mode"[[:space:]]*:[[:space:]]*"([^"]+)".*/\1/')"
  if [[ "$risk_mode" != "ANALYZE_ONLY" && "$risk_mode" != "SUGGEST_ACTION" && "${RUN_WRITE_RISK_TESTS:-false}" != "true" ]]; then
    echo "Skipping write-risk payload $payload_file because RUN_WRITE_RISK_TESTS is not true" >&2
    return 0
  fi
  mkdir -p "$ROOT_DIR/reports"
  echo "Calling ${PAYROLL_AGENT_RUNTIME_URL} with $(basename "$payload_file")"
  curl --max-time 15 -sS -X POST "${PAYROLL_AGENT_RUNTIME_URL}" -H "Content-Type: application/json" --data-binary "@$payload_file" \
    | tee "$ROOT_DIR/reports/$(basename "$payload_file" .json)_response.json"
  echo
}
cmd="${1:-}"; shift || true
case "$cmd" in
  check)
    need curl; need python3
    command -v jq >/dev/null 2>&1 && echo "jq: OK" || echo "jq: optional but recommended"
    echo "ROOT_DIR=$ROOT_DIR"
    echo "PAYROLL_AGENT_RUNTIME_URL=${PAYROLL_AGENT_RUNTIME_URL:-not set}"
    echo "OIC_BASE_URL=${OIC_BASE_URL:-not set}"
    echo "RUN_WRITE_RISK_TESTS=${RUN_WRITE_RISK_TESTS:-false}"
    ;;
  list)
    python3 - <<PY
import json
from pathlib import Path
cat=json.load(open(Path('$ROOT_DIR')/'config/accelerator_catalog.json'))
for item in cat['items']:
    print(f"{item['code']:42} {item['type']:22} {item['riskLevel']:10} {item['name']}")
PY
    ;;
  scaffold) "$SCRIPT_DIR/scaffold_payroll_recipe.py" "$@" ;;
  mock-server) exec python3 "$SCRIPT_DIR/mock_hcm_payroll_agent.py" ;;
  generate-postman) exec python3 "$SCRIPT_DIR/generate_postman.py" ;;
  import-package) "$SCRIPT_DIR/import_oic_package.sh" "$@" ;;
  import-all-packages)
    python3 - <<PY | while read -r par; do [[ -f "$ROOT_DIR/$par" ]] && "$SCRIPT_DIR/import_oic_package.sh" "$ROOT_DIR/$par" || echo "Missing $ROOT_DIR/$par - skipping"; done
import json
from pathlib import Path
cfg=json.load(open(Path('$ROOT_DIR')/'config/package_config.json'))
for p in cfg['packages']:
    print(p['parFile'])
PY
    ;;
  activate-package-integrations) "$SCRIPT_DIR/activate_package_integrations.sh" ;;
  configure-resources) "$SCRIPT_DIR/configure_package_resources.sh" ;;
  run-usecase) [[ $# -ge 1 ]] || { echo "payload name required" >&2; exit 1; }; run_usecase "$1" ;;
  run-all-usecases) for f in "$ROOT_DIR"/payloads/*.json; do run_usecase "$f"; done ;;
  run-tests) "$ROOT_DIR/tests/test_accelerator_endpoints.sh" ;;
  *) usage; [[ -z "$cmd" ]] || exit 1 ;;
esac
