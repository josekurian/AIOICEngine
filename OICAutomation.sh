#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${PROJECT_DIR}/.env"

if [[ -f "$ENV_FILE" ]]; then
  # shellcheck disable=SC1090
  source "$ENV_FILE"
else
  echo "WARN: .env not found. Copy .env.sample to .env and update values."
fi

EXECUTION_MODE="${EXECUTION_MODE:-DRY_RUN}"
OIC_AUTH_MODE="${OIC_AUTH_MODE:-OAUTH}"
AIOIC_RUNTIME_URL="${AIOIC_RUNTIME_URL:-http://127.0.0.1:8088/agent/aioic/run}"
MOCK_AIOIC_RUNTIME_URL="${MOCK_AIOIC_RUNTIME_URL:-http://127.0.0.1:8088/agent/aioic/run}"
RUN_WRITE_RISK_TESTS="${RUN_WRITE_RISK_TESTS:-false}"

log(){ printf '[%s] %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*"; }
fail(){ echo "ERROR: $*" >&2; exit 1; }

require_cmd(){ command -v "$1" >/dev/null 2>&1 || fail "Required command not found: $1"; }

access_token(){
  if [[ "$OIC_AUTH_MODE" == "OAUTH" ]]; then
    if [[ -z "${OIC_TOKEN_URL:-}" || -z "${OIC_CLIENT_ID:-}" || -z "${OIC_CLIENT_SECRET:-}" || -z "${OIC_SCOPE:-}" ]]; then
      echo ""
      return 0
    fi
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
    else
      printf -- ""
    fi
  fi
}

check(){
  log "Checking local dependencies"
  require_cmd curl
  require_cmd jq
  require_cmd python3
  log "PROJECT_DIR=${PROJECT_DIR}"
  log "EXECUTION_MODE=${EXECUTION_MODE}"
  log "AIOIC_RUNTIME_URL=${AIOIC_RUNTIME_URL}"
  log "Check complete"
}

mock_server(){
  log "Starting local mock AIOICEngine server on ${MOCK_HOST:-127.0.0.1}:${MOCK_PORT:-8088}"
  python3 "${PROJECT_DIR}/scripts/mock_aioicengine.py"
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

run_capability(){
  local code="$1"
  local payload="${PROJECT_DIR}/tests/payloads/${code}.json"
  [[ -f "$payload" ]] || fail "Payload not found for capability: $code"
  post_json "${AIOIC_RUNTIME_URL}" "$payload"
}

run_all_capabilities(){
  local url="${AIOIC_RUNTIME_URL}"
  if [[ "$EXECUTION_MODE" == "MOCK" ]]; then
    url="${MOCK_AIOIC_RUNTIME_URL}"
  fi
  for f in "${PROJECT_DIR}"/tests/payloads/*.json; do
    local code
    code="$(basename "$f" .json)"
    local risk
    risk="$(jq -r '.riskLevel // "READ_ONLY"' "$f")"
    if [[ "$risk" == "WRITE_RISK" && "$RUN_WRITE_RISK_TESTS" != "true" ]]; then
      log "Skipping write-risk test ${code}; set RUN_WRITE_RISK_TESTS=true to run"
      continue
    fi
    post_json "$url" "$f"
  done
}

import_package(){
  log "Importing package: ${OIC_PACKAGE_FILE:-packages/AIOICENGINE_PKG.par}"
  [[ "$EXECUTION_MODE" != "DRY_RUN" ]] || { log "DRY_RUN: would import OIC package"; return 0; }
  [[ -f "${PROJECT_DIR}/${OIC_PACKAGE_FILE}" ]] || fail "Package file not found: ${OIC_PACKAGE_FILE}"
  curl -sS -X POST "${OIC_BASE_URL}/ic/api/integration/v1/packages/archive" \
    $(curl_auth_args) \
    -F "file=@${PROJECT_DIR}/${OIC_PACKAGE_FILE}" \
    -F "type=application/octet-stream" | jq .
}

activate_integrations(){
  log "Activating integrations listed in config/oic_tools_manifest.yaml"
  [[ "$EXECUTION_MODE" != "DRY_RUN" ]] || { log "DRY_RUN: would activate integrations"; return 0; }
  log "Implement activation call per exported integration ids and versions."
}

create_prompt_templates(){
  log "Creating/updating prompt templates from config/prompt_templates"
  [[ "$EXECUTION_MODE" != "DRY_RUN" ]] || { log "DRY_RUN: would create prompt templates"; return 0; }
  log "Use OIC AI prompt template API or project UI/API where available in your tenant."
}

create_agent(){
  log "Creating/updating AIOICEngine agents from config/agents.yaml"
  [[ "$EXECUTION_MODE" != "DRY_RUN" ]] || { log "DRY_RUN: would create AI agents"; return 0; }
  log "Use OIC AI agent API or project UI/API where available in your tenant."
}

monitor(){
  log "Monitoring placeholder: query OIC integration instances, flow instances, and logs."
}

case "${1:-help}" in
  check) check ;;
  mock-server) mock_server ;;
  import-package) import_package ;;
  activate-integrations) activate_integrations ;;
  create-prompt-templates) create_prompt_templates ;;
  create-agent) create_agent ;;
  run-capability) run_capability "${2:?usage: ./OICAutomation.sh run-capability CAPABILITY_CODE}" ;;
  run-all-capabilities) run_all_capabilities ;;
  monitor) monitor ;;
  help|*)
    cat <<EOF
Usage: ./OICAutomation.sh <command>

Commands:
  check
  mock-server
  import-package
  activate-integrations
  create-prompt-templates
  create-agent
  run-capability <CAPABILITY_CODE>
  run-all-capabilities
  monitor
EOF
    ;;
esac
