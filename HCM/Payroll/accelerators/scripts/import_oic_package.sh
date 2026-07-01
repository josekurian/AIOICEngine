#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
source "$ROOT_DIR/.env"
PAR_FILE="${1:?Usage: import_oic_package.sh packages/PACKAGE.par}"
[[ -f "$PAR_FILE" ]] || { echo "Package file not found: $PAR_FILE" >&2; exit 1; }
ENDPOINT="${OIC_BASE_URL%/}/ic/api/integration/v1/packages/archive"
AUTH=()
case "${OIC_AUTH_MODE:-BEARER}" in
  BASIC) AUTH=(-u "${OIC_USERNAME}:${OIC_PASSWORD}") ;;
  BEARER) AUTH=(-H "Authorization: Bearer ${OIC_ACCESS_TOKEN}") ;;
  CLIENT_CREDENTIALS) AUTH=(-H "Authorization: Bearer $($SCRIPT_DIR/get_oic_token.sh)") ;;
  *) echo "Unsupported OIC_AUTH_MODE=$OIC_AUTH_MODE" >&2; exit 1 ;;
esac
mkdir -p "$ROOT_DIR/reports"
echo "Importing package $PAR_FILE to $ENDPOINT"
curl -sS -X POST "${AUTH[@]}" -F "file=@${PAR_FILE}" -F "type=application/octet-stream" "$ENDPOINT" \
  | tee "$ROOT_DIR/reports/import_$(basename "$PAR_FILE" .par).json"
echo
