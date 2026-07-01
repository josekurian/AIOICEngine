#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
source "$ROOT_DIR/.env"
AUTH=()
case "${OIC_AUTH_MODE:-BEARER}" in
  BASIC) AUTH=(-u "${OIC_USERNAME}:${OIC_PASSWORD}") ;;
  BEARER) AUTH=(-H "Authorization: Bearer ${OIC_ACCESS_TOKEN}") ;;
  CLIENT_CREDENTIALS) AUTH=(-H "Authorization: Bearer $($SCRIPT_DIR/get_oic_token.sh)") ;;
  *) echo "Unsupported OIC_AUTH_MODE=$OIC_AUTH_MODE" >&2; exit 1 ;;
esac
mkdir -p "$ROOT_DIR/reports"
python3 - <<PY | while IFS=$'\t' read -r integration package; do
import json, urllib.parse
from pathlib import Path
cfg=json.load(open(Path('$ROOT_DIR')/'config/package_config.json'))
for pkg in cfg['packages']:
    if not pkg.get('activate', True): continue
    for integ in pkg.get('integrations', []):
        print(urllib.parse.quote(integ, safe='') + '\t' + pkg['packageName'])
PY
  echo "Activating $integration from $package"
  URL="${OIC_BASE_URL%/}/ic/api/integration/v1/integrations/${integration}"
  [[ -n "${OIC_INTEGRATION_INSTANCE:-}" ]] && URL="$URL?integrationInstance=${OIC_INTEGRATION_INSTANCE}"
  curl -sS -X POST "${AUTH[@]}" \
    -H "Content-Type: application/json" \
    -H "X-HTTP-Method-Override: PATCH" \
    -d '{"status":"ACTIVATED"}' "$URL" | tee -a "$ROOT_DIR/reports/activation_results.jsonl"
  echo
done
