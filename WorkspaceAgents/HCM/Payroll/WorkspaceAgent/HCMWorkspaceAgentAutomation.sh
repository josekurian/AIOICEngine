#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [[ -f .env ]]; then
  # shellcheck disable=SC1091
  source .env
fi

WORKSPACE_AGENT_RUNTIME_URL="${WORKSPACE_AGENT_RUNTIME_URL:-http://127.0.0.1:8091/agent/hcm/payroll/workspace/run}"
RUN_WRITE_RISK_TESTS="${RUN_WRITE_RISK_TESTS:-false}"

usage() {
  cat <<'EOF'
Usage: ./HCMWorkspaceAgentAutomation.sh <command> [args]

Commands:
  check                         Validate local scripts and JSON files
  list-actions                  List supported Workspace Agent action codes
  show-agent                    Print agent manifest
  generate-postman              Validate Postman collection
  mock-server                   Start local mock Workspace Agent server
  lint-formula <file>           Static analyze a Fast Formula file
  validate-extract <file>       Validate an extract design JSON file
  run-action <ACTION_CODE>      Execute one test payload against runtime endpoint
  run-tests                     Execute safe test payloads
  run-all                       Execute all payloads, including write-risk
  package                       Create a zip package of this workspace
EOF
}

require_cmd() { command -v "$1" >/dev/null 2>&1 || { echo "Missing command: $1" >&2; exit 1; }; }

check() {
  require_cmd python3
  require_cmd curl
  python3 -m json.tool config/agent_manifest.json >/dev/null
  python3 -m json.tool config/oic_tool_manifest.json >/dev/null
  python3 -m json.tool config/action_catalog.json >/dev/null
  python3 -m json.tool config/prompt_templates/prompt_templates.json >/dev/null
  python3 -m json.tool config/knowledge/rag_queries.json >/dev/null
  python3 -m json.tool config/knowledge/fast_formula_error_catalog.json >/dev/null
  for f in tests/payloads/*.json; do python3 -m json.tool "$f" >/dev/null; done
  bash -n HCMWorkspaceAgentAutomation.sh
  python3 -m py_compile mock/mock_hcm_payroll_workspace_agent.py scripts/fast_formula_linter.py scripts/extract_design_validator.py
  echo "OK: local validation complete."
}

list_actions() {
  python3 - <<'PY'
import json
for a in json.load(open('config/action_catalog.json')):
    print(f"{a['actionCode']:<35} {a['description']}")
PY
}

run_action() {
  local action="${1:-}"
  [[ -n "$action" ]] || { echo "Action code required" >&2; exit 2; }
  local payload="tests/payloads/${action}.json"
  [[ -f "$payload" ]] || { echo "Payload not found: $payload" >&2; exit 2; }
  echo "Calling $WORKSPACE_AGENT_RUNTIME_URL with $payload"
  curl -sS -X POST "$WORKSPACE_AGENT_RUNTIME_URL" -H 'Content-Type: application/json' --data-binary "@$payload" | python3 -m json.tool
}

run_tests() {
  local skip='TEST_EXTRACT_RUN RELEASE_WORKSPACE_ARTIFACTS'
  for f in tests/payloads/*.json; do
    local action
    action="$(basename "$f" .json)"
    if [[ "$RUN_WRITE_RISK_TESTS" != "true" && " $skip " == *" $action "* ]]; then
      echo "SKIP write-risk: $action"
      continue
    fi
    echo "--- $action ---"
    curl -sS -X POST "$WORKSPACE_AGENT_RUNTIME_URL" -H 'Content-Type: application/json' --data-binary "@$f" | python3 -m json.tool >/tmp/aioic_ws_resp.json
    python3 - <<'PY'
import json
r=json.load(open('/tmp/aioic_ws_resp.json'))
print(r.get('status'), '-', r.get('selectedSubAgent'), '-', r.get('summary'))
PY
  done
}

case "${1:-}" in
  check) check ;;
  list-actions) list_actions ;;
  show-agent) python3 -m json.tool config/agent_manifest.json ;;
  generate-postman) python3 -m json.tool postman/HCM_Payroll_Workspace_Agent.postman_collection.json >/dev/null && echo "OK: postman collection valid." ;;
  mock-server) python3 mock/mock_hcm_payroll_workspace_agent.py ;;
  lint-formula) python3 scripts/fast_formula_linter.py "${2:-samples/fast_formulas/AIOIC_EXTRACT_ACTIVE_US_EMPLOYEES.ff}" ;;
  validate-extract) python3 scripts/extract_design_validator.py "${2:-samples/extract_specs/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.json}" ;;
  run-action) run_action "${2:-}" ;;
  run-tests) run_tests ;;
  run-all) RUN_WRITE_RISK_TESTS=true run_tests ;;
  package) cd .. && zip -qr HCM_Payroll_WorkspaceAgent.zip WorkspaceAgent && echo "Created $(pwd)/HCM_Payroll_WorkspaceAgent.zip" ;;
  *) usage ;;
esac
