#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HCM_DIR="${PROJECT_DIR}/HCM"
ENV_FILE="${PROJECT_DIR}/.env"

if [[ -f "$ENV_FILE" ]]; then
  # shellcheck disable=SC1090
  source "$ENV_FILE"
fi

EXECUTION_MODE="${EXECUTION_MODE:-DRY_RUN}"
HCM_AGENT_RUNTIME_URL="${HCM_AGENT_RUNTIME_URL:-http://127.0.0.1:8090/agent/hcm/run}"
MOCK_HCM_AGENT_RUNTIME_URL="${MOCK_HCM_AGENT_RUNTIME_URL:-http://127.0.0.1:8090/agent/hcm/run}"
RUN_WRITE_RISK_TESTS="${RUN_WRITE_RISK_TESTS:-false}"
OIC_AUTH_MODE="${OIC_AUTH_MODE:-OAUTH}"

log(){ printf '[%s] %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*"; }
fail(){ echo "ERROR: $*" >&2; exit 1; }
require_cmd(){ command -v "$1" >/dev/null 2>&1 || fail "Required command not found: $1"; }

access_token(){
  if [[ "$OIC_AUTH_MODE" == "OAUTH" && -n "${OIC_TOKEN_URL:-}" ]]; then
    curl -sS -u "${OIC_CLIENT_ID}:${OIC_CLIENT_SECRET}" \
      -H 'Content-Type: application/x-www-form-urlencoded;charset=UTF-8' \
      -d "grant_type=client_credentials&scope=${OIC_SCOPE}" \
      "${OIC_TOKEN_URL}" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("access_token", ""))'
  else
    echo ""
  fi
}

curl_auth_args(){
  if [[ "$OIC_AUTH_MODE" == "BASIC" ]]; then
    printf -- "-u %q:%q" "${OIC_USERNAME:-}" "${OIC_PASSWORD:-}"
  else
    local tok="$(access_token)"
    if [[ -n "$tok" ]]; then
      printf -- "-H %q" "Authorization: Bearer ${tok}"
    fi
  fi
}

check(){
  require_cmd curl
  require_cmd jq
  require_cmd python3
  log "PROJECT_DIR=${PROJECT_DIR}"
  log "HCM_DIR=${HCM_DIR}"
  log "EXECUTION_MODE=${EXECUTION_MODE}"
  log "HCM_AGENT_RUNTIME_URL=${HCM_AGENT_RUNTIME_URL}"
  log "Modules: $(jq -r '.modules | length' "${HCM_DIR}/_common/config/hcm_module_manifest.json")"
}

mock_server(){
  log "Starting HCM mock agent server on ${MOCK_HCM_HOST:-127.0.0.1}:${MOCK_HCM_PORT:-8090}"
  python3 "${PROJECT_DIR}/scripts/mock_hcm_agent.py"
}

post_json(){
  local url="$1"
  local file="$2"
  log "POST ${url} <= ${file}"
  if [[ "$EXECUTION_MODE" == "DRY_RUN" ]]; then
    jq . "$file" >/dev/null
    echo "DRY_RUN accepted payload: ${file}"
    return 0
  fi
  curl -sS -X POST "$url" \
    -H 'Content-Type: application/json' \
    $(curl_auth_args) \
    --data-binary "@${file}" | jq .
}

run_usecase(){
  local module="$1"
  local code="$2"
  local payload="${HCM_DIR}/tests/payloads/${module}/${code}.json"
  [[ -f "$payload" ]] || fail "Payload not found: $payload"
  local url="${HCM_AGENT_RUNTIME_URL}"
  [[ "$EXECUTION_MODE" == "MOCK" ]] && url="${MOCK_HCM_AGENT_RUNTIME_URL}"
  post_json "$url" "$payload"
}

run_module(){
  local module="$1"
  local url="${HCM_AGENT_RUNTIME_URL}"
  [[ "$EXECUTION_MODE" == "MOCK" ]] && url="${MOCK_HCM_AGENT_RUNTIME_URL}"
  for f in "${HCM_DIR}/tests/payloads/${module}"/*.json; do
    [[ -e "$f" ]] || continue
    local risk
    risk="$(jq -r '.riskLevel // "READ_ONLY"' "$f")"
    if [[ "$risk" == "WRITE_RISK" && "$RUN_WRITE_RISK_TESTS" != "true" ]]; then
      log "Skipping write-risk payload $(basename "$f")"
      continue
    fi
    post_json "$url" "$f"
  done
}

run_all_modules(){
  for d in "${HCM_DIR}/tests/payloads"/*; do
    [[ -d "$d" ]] || continue
    run_module "$(basename "$d")"
  done
}

create_prompt_templates(){
  log "Creating/updating HCM prompt templates from HCM/*/config/prompt_templates.json"
  [[ "$EXECUTION_MODE" != "DRY_RUN" ]] || { log "DRY_RUN: would create HCM prompt templates"; return 0; }
  log "Implement OIC prompt template API or use project UI/API supported by your tenant."
}

create_agents(){
  log "Creating/updating HCM agents using HCM module manifests"
  [[ "$EXECUTION_MODE" != "DRY_RUN" ]] || { log "DRY_RUN: would create HCM agents"; return 0; }
  log "Implement OIC AI agent API or use project UI/API supported by your tenant."
}

case "${1:-help}" in
  check) check ;;
  mock-server) mock_server ;;
  run-usecase) run_usecase "${2:?module code required}" "${3:?usecase code required}" ;;
  run-module) run_module "${2:?module code required}" ;;
  run-all-modules) run_all_modules ;;
  create-prompt-templates) create_prompt_templates ;;
  create-agents) create_agents ;;
  help|*)
    cat <<EOF
Usage: ./HCM/HCMAutomation.sh <command>

Commands:
  check
  mock-server
  run-usecase <MODULE_CODE> <USECASE_CODE>
  run-module <MODULE_CODE>
  run-all-modules
  create-prompt-templates
  create-agents

Examples:
  EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module CORE_HR
  EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-all-modules
EOF
    ;;
esac
