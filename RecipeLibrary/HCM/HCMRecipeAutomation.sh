#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${SCRIPT_DIR}/.env"
CATALOG="${SCRIPT_DIR}/config/recipes_catalog.json"
LOG_DIR="${SCRIPT_DIR}/logs"
mkdir -p "${LOG_DIR}" "${SCRIPT_DIR}/reports" "${SCRIPT_DIR}/postman"
if [[ -f "${ENV_FILE}" ]]; then source "${ENV_FILE}"; else echo "WARN: .env not found. Using default MOCK mode. Copy .env.sample to .env for real OIC runs."; fi
RUNTIME_MODE="${RUNTIME_MODE:-MOCK}"; RUN_WRITE_RISK_TESTS="${RUN_WRITE_RISK_TESTS:-false}"; MOCK_HOST="${MOCK_HOST:-127.0.0.1}"; MOCK_PORT="${MOCK_PORT:-8095}"
OIC_BASE_URL="${OIC_BASE_URL:-}"; OIC_INTEGRATION_BASE_PATH="${OIC_INTEGRATION_BASE_PATH:-/ic/api/integration/v1}"; OIC_AUTH_MODE="${OIC_AUTH_MODE:-OAUTH}"; OIC_ACCESS_TOKEN="${OIC_ACCESS_TOKEN:-}"
OIC_USERNAME="${OIC_USERNAME:-}"; OIC_PASSWORD="${OIC_PASSWORD:-}"; OIC_CLIENT_ID="${OIC_CLIENT_ID:-}"; OIC_CLIENT_SECRET="${OIC_CLIENT_SECRET:-}"; OIC_TOKEN_URL="${OIC_TOKEN_URL:-}"; OIC_SCOPE="${OIC_SCOPE:-}"
OPENAI_ENABLED="${OPENAI_ENABLED:-false}"; OPENAI_API_KEY="${OPENAI_API_KEY:-}"; OPENAI_MODEL="${OPENAI_MODEL:-gpt-4.1-mini}"
log(){ printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" | tee -a "${LOG_DIR}/hcm_recipe_automation.log"; }
fail(){ log "ERROR: $*"; exit 1; }
need(){ command -v "$1" >/dev/null 2>&1 || fail "Required command not found: $1"; }
usage(){ cat <<'USAGE'
AIOICEngine HCM Recipe Library Automation
Usage: ./HCMRecipeAutomation.sh <command> [args]
Commands:
  check | list | show <RECIPE_CODE> | init-local | generate-postman | mock-server
  run-recipe <RECIPE_CODE> | run-all | run-tests
  import-packages | activate-integrations | create-prompt-templates
  evaluate-openai <RECIPE_CODE> | scaffold-recipe <Payroll|Benefits> <RECIPE_CODE> <PACKAGE_NAME>
USAGE
}
check(){ need bash; need curl; need python3; [[ -f "${CATALOG}" ]] || fail "Missing catalog: ${CATALOG}"; python3 - <<PY
import json, pathlib, sys
base=pathlib.Path('${SCRIPT_DIR}'); paths=list(base.glob('**/*.json')); errs=[]
for p in paths:
    try: json.loads(p.read_text())
    except Exception as e: errs.append(f'{p}: {e}')
if errs: print('\n'.join(errs)); sys.exit(1)
print(f'Validated {len(paths)} JSON files')
PY
log "Check complete. Runtime mode: ${RUNTIME_MODE}"; }
recipe_json(){ local code="$1"; python3 - <<PY
import json, sys
cat=json.load(open('${CATALOG}'))
for r in cat['recipes']:
    if r['recipeCode']=='${code}': print(json.dumps(r, indent=2)); sys.exit(0)
print('Recipe not found: ${code}', file=sys.stderr); sys.exit(2)
PY
}
recipe_field(){ local code="$1" field="$2"; python3 - <<PY
import json, sys
cat=json.load(open('${CATALOG}'))
for r in cat['recipes']:
    if r['recipeCode']=='${code}': print(r['${field}']); sys.exit(0)
sys.exit(1)
PY
}
list_recipes(){ python3 - <<PY
import json
cat=json.load(open('${CATALOG}'))
for r in cat['recipes']: print(f"{r['domain']:8} | {r['riskLevel']:6} | {r['defaultMode']:20} | {r['recipeCode']} | {r['description']}")
PY
}
show_recipe(){ [[ $# -eq 1 ]] || fail "Usage: show <RECIPE_CODE>"; recipe_json "$1"; }
init_local(){ mkdir -p "${SCRIPT_DIR}/"{logs,reports,approvals,postman,packages/Payroll,packages/Benefits,mocks}; log "Initialized folders under ${SCRIPT_DIR}"; }
generate_postman(){ python3 - <<PY
import json, pathlib
base=pathlib.Path('${SCRIPT_DIR}'); cat=json.load(open(base/'config/recipes_catalog.json')); items=[]
for r in cat['recipes']:
    payload=json.load(open(base/'tests/payloads'/f"{r['recipeCode']}.json")); path='/agent/hcm/payroll/run' if r['domain']=='Payroll' else '/agent/hcm/benefits/run'
    items.append({'name':r['recipeCode'],'request':{'method':'POST','header':[{'key':'Content-Type','value':'application/json'},{'key':'Authorization','value':'Bearer {{access_token}}'}],'url':{'raw':'{{base_url}}'+path,'host':['{{base_url}}'],'path':path.strip('/').split('/')},'body':{'mode':'raw','raw':json.dumps(payload, indent=2)}}})
collection={'info':{'name':'AIOICEngine HCM Recipe Library','schema':'https://schema.getpostman.com/json/collection/v2.1.0/collection.json'},'item':items}
env={'name':'AIOICEngine HCM Recipe Library Environment','values':[{'key':'base_url','value':'http://${MOCK_HOST}:${MOCK_PORT}','enabled':True},{'key':'access_token','value':'mock-token','enabled':True}]}
(base/'postman/AIOICEngine_HCM_RecipeLibrary.postman_collection.json').write_text(json.dumps(collection,indent=2)); (base/'postman/AIOICEngine_HCM_RecipeLibrary.postman_environment.json').write_text(json.dumps(env,indent=2))
print('Generated Postman assets')
PY
log "Generated Postman collection and environment."; }
mock_server(){ log "Starting mock server at http://${MOCK_HOST}:${MOCK_PORT}"; python3 - <<'PY'
import json, os
from http.server import HTTPServer, BaseHTTPRequestHandler
host=os.environ.get('MOCK_HOST','127.0.0.1'); port=int(os.environ.get('MOCK_PORT','8095'))
class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        raw=self.rfile.read(int(self.headers.get('content-length','0') or 0)).decode('utf-8') or '{}'
        try: payload=json.loads(raw)
        except Exception: payload={'raw':raw}
        code=payload.get('recipeCode','UNKNOWN'); mode=payload.get('mode','ANALYZE_ONLY')
        high=any(x in code for x in ['HDL','ELEMENT','CARRIER','LIFE_EVENT','DEDUCTION','TAX_CARD'])
        status='APPROVAL_REQUIRED' if high or mode not in ['ANALYZE_ONLY','SUGGEST_ACTION'] else 'MOCK_SUCCESS'
        resp={'requestId':payload.get('requestId','MOCK-REQ'),'conversationId':payload.get('conversationId','MOCK-CONV'),'recipeCode':code,'status':status,'riskLevel':'HIGH' if high else 'LOW','summary':f'Mock execution completed for {code}. This validates endpoint, schema, approval, and agent orchestration flow.','agentActions':['validated payload','selected allowed OIC tools','performed mock RAG query','applied approval policy','generated structured response'],'findings':[{'type':'MOCK_FINDING','severity':'INFO','message':'Replace mock endpoint with OIC wrapper endpoint for real execution.'}],'recommendedNextAction':'Review result and deploy real OIC package for integration testing.','humanApprovalRequired':bool(high or mode not in ['ANALYZE_ONLY','SUGGEST_ACTION'])}
        data=json.dumps(resp,indent=2).encode(); self.send_response(200); self.send_header('content-type','application/json'); self.send_header('content-length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        data=json.dumps({'status':'ok','service':'AIOICEngine HCM Recipe Library Mock'}).encode(); self.send_response(200); self.send_header('content-type','application/json'); self.send_header('content-length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def log_message(self,fmt,*args): print(fmt % args)
HTTPServer((host,port),Handler).serve_forever()
PY
}
oic_token(){ if [[ -n "${OIC_ACCESS_TOKEN}" ]]; then echo "${OIC_ACCESS_TOKEN}"; return 0; fi; [[ "${OIC_AUTH_MODE}" == "OAUTH" ]] || return 0; [[ -n "${OIC_CLIENT_ID}" && -n "${OIC_CLIENT_SECRET}" && -n "${OIC_TOKEN_URL}" && -n "${OIC_SCOPE}" ]] || fail "OAuth configuration missing in .env"; curl -sS -u "${OIC_CLIENT_ID}:${OIC_CLIENT_SECRET}" -H "Content-Type: application/x-www-form-urlencoded" -d "grant_type=client_credentials&scope=${OIC_SCOPE}" "${OIC_TOKEN_URL}" | python3 -c "import json,sys; print(json.load(sys.stdin).get('access_token',''))"; }
runtime_url(){ local domain="$1"; if [[ "${RUNTIME_MODE}" == "MOCK" ]]; then [[ "${domain}" == "Payroll" ]] && echo "http://${MOCK_HOST}:${MOCK_PORT}/agent/hcm/payroll/run" || echo "http://${MOCK_HOST}:${MOCK_PORT}/agent/hcm/benefits/run"; else [[ -n "${OIC_BASE_URL}" ]] || fail "OIC_BASE_URL missing"; [[ "${domain}" == "Payroll" ]] && echo "${OIC_BASE_URL}/ic/api/integration/v1/flows/rest/AIOIC_HCM_RECIPE_WRAPPER/1.0/agent/hcm/payroll/run" || echo "${OIC_BASE_URL}/ic/api/integration/v1/flows/rest/AIOIC_HCM_RECIPE_WRAPPER/1.0/agent/hcm/benefits/run"; fi; }
run_recipe(){ [[ $# -eq 1 ]] || fail "Usage: run-recipe <RECIPE_CODE>"; local code="$1" domain risk payload url out; domain="$(recipe_field "$code" domain)"; risk="$(recipe_field "$code" riskLevel)"; if [[ "${risk}" == "HIGH" && "${RUN_WRITE_RISK_TESTS}" != "true" ]]; then log "Skipping high-risk recipe ${code}. Set RUN_WRITE_RISK_TESTS=true to execute."; return 0; fi; payload="${SCRIPT_DIR}/tests/payloads/${code}.json"; [[ -f "${payload}" ]] || fail "Missing payload: ${payload}"; url="$(runtime_url "$domain")"; out="${SCRIPT_DIR}/reports/${code}_response.json"; log "Running ${code} against ${url}"; if [[ "${RUNTIME_MODE}" == "MOCK" ]]; then curl -sS -X POST "${url}" -H 'Content-Type: application/json' --data-binary "@${payload}" | tee "${out}" >/dev/null; elif [[ "${OIC_AUTH_MODE}" == "BASIC" ]]; then curl -sS -X POST "${url}" -u "${OIC_USERNAME}:${OIC_PASSWORD}" -H 'Content-Type: application/json' --data-binary "@${payload}" | tee "${out}" >/dev/null; else local token; token="$(oic_token)"; curl -sS -X POST "${url}" -H "Authorization: Bearer ${token}" -H 'Content-Type: application/json' --data-binary "@${payload}" | tee "${out}" >/dev/null; fi; python3 - <<PY
import json, sys
d=json.load(open('${out}')); required=['requestId','conversationId','recipeCode','status','summary','humanApprovalRequired']; missing=[x for x in required if x not in d]
if missing: print('Missing response fields:', missing); sys.exit(1)
print(json.dumps({'recipeCode':d.get('recipeCode'),'status':d.get('status'),'humanApprovalRequired':d.get('humanApprovalRequired')}, indent=2))
PY
}
run_all(){ python3 - <<PY > "${SCRIPT_DIR}/.recipe_list.tmp"
import json
cat=json.load(open('${CATALOG}'))
for r in cat['recipes']: print(r['recipeCode'])
PY
while read -r code; do [[ -n "$code" ]] && run_recipe "$code"; done < "${SCRIPT_DIR}/.recipe_list.tmp"; rm -f "${SCRIPT_DIR}/.recipe_list.tmp"; log "Run-all complete. Responses are in reports/."; }
run_tests(){ check; run_all; python3 - <<PY
import json, pathlib, sys
files=list(pathlib.Path('${SCRIPT_DIR}/reports').glob('*_response.json'))
if not files: print('No response files generated'); sys.exit(1)
fail=[]
for f in files:
    d=json.loads(f.read_text())
    for k in ['requestId','conversationId','recipeCode','status','summary','humanApprovalRequired']:
        if k not in d: fail.append(f'{f.name}: missing {k}')
if fail: print('\n'.join(fail)); sys.exit(1)
print(f'Smoke tests passed for {len(files)} response files')
PY
}
import_packages(){ [[ "${RUNTIME_MODE}" != "MOCK" ]] || { log "MOCK mode: import-packages skipped."; return 0; }; [[ -n "${OIC_BASE_URL}" ]] || fail "OIC_BASE_URL missing"; local token pkg; token="$(oic_token)"; shopt -s nullglob; for pkg in "${SCRIPT_DIR}"/packages/Payroll/*.par "${SCRIPT_DIR}"/packages/Benefits/*.par; do log "Importing package ${pkg}"; curl -sS -X POST "${OIC_BASE_URL}${OIC_INTEGRATION_BASE_PATH}/packages/archive" -H "Authorization: Bearer ${token}" -F "file=@${pkg}" | tee -a "${LOG_DIR}/package_import.log" >/dev/null; done; }
activate_integrations(){ [[ "${RUNTIME_MODE}" != "MOCK" ]] || { log "MOCK mode: activate-integrations skipped."; return 0; }; log "Activation is environment-specific. Update this function with integration IDs after package import."; }
create_prompt_templates(){ [[ "${RUNTIME_MODE}" != "MOCK" ]] || { log "MOCK mode: create-prompt-templates skipped. Templates are in config/prompt_templates.json"; return 0; }; log "Use config/prompt_templates.json as source payload for your OIC prompt template API/project setup."; }
evaluate_openai(){ [[ $# -eq 1 ]] || fail "Usage: evaluate-openai <RECIPE_CODE>"; [[ "${OPENAI_ENABLED}" == "true" ]] || fail "OPENAI_ENABLED is not true"; [[ -n "${OPENAI_API_KEY}" ]] || fail "OPENAI_API_KEY missing"; local code="$1" report="${SCRIPT_DIR}/reports/${code}_response.json"; [[ -f "${report}" ]] || fail "Run recipe first; missing ${report}"; log "Calling OpenAI sidecar evaluator for ${code}"; python3 - <<PY
import json, urllib.request
code='${code}'; report=json.load(open('${report}'))
prompt=f"Evaluate this HCM AI recipe response for schema validity, policy compliance, PII masking, and approval routing. Return JSON only. Recipe: {code}. Response: {json.dumps(report)}"
body={"model":"${OPENAI_MODEL}","input":prompt}
req=urllib.request.Request('https://api.openai.com/v1/responses', data=json.dumps(body).encode(), headers={'Content-Type':'application/json','Authorization':'Bearer ${OPENAI_API_KEY}'})
with urllib.request.urlopen(req, timeout=60) as resp: data=json.loads(resp.read().decode())
print(json.dumps(data, indent=2)[:4000])
PY
}
scaffold_recipe(){ [[ $# -eq 3 ]] || fail "Usage: scaffold-recipe <Payroll|Benefits> <RECIPE_CODE> <PACKAGE_NAME>"; local domain="$1" code="$2" pkg="$3" dir="${SCRIPT_DIR}/recipes/${domain}/${code}"; mkdir -p "${dir}/"{docs,config,tests,packages,reports,approvals}; cat > "${dir}/config/recipe_manifest.json" <<EOF
{"recipeCode":"${code}","packageName":"${pkg}","version":"01.00.0000","module":"HCM ${domain}","domain":"${domain}","description":"TODO: describe the new recipe","riskLevel":"MEDIUM","defaultMode":"ANALYZE_ONLY","requiresHumanApproval":true,"entryEndpoint":"/agent/hcm/${domain,,}/run","oicTools":[],"requiredPayloadFields":[],"aiCapabilities":["OIC_AI_AGENT_ACTION","PROMPT_TEMPLATE","RAG_QUERY","TOOL_ORCHESTRATION"],"openAICapabilities":["structured_outputs","evaluation","guardrails"]}
EOF
log "Scaffolded ${dir}. Add it to config/recipes_catalog.json to include in automation."; }
cmd="${1:-help}"; shift || true
case "${cmd}" in check) check "$@";; list) list_recipes "$@";; show) show_recipe "$@";; init-local) init_local "$@";; generate-postman) generate_postman "$@";; mock-server) export MOCK_HOST MOCK_PORT; mock_server "$@";; run-recipe) run_recipe "$@";; run-all) run_all "$@";; run-tests) run_tests "$@";; import-packages) import_packages "$@";; activate-integrations) activate_integrations "$@";; create-prompt-templates) create_prompt_templates "$@";; evaluate-openai) evaluate_openai "$@";; scaffold-recipe) scaffold_recipe "$@";; help|-h|--help) usage;; *) usage; fail "Unknown command: ${cmd}";; esac
