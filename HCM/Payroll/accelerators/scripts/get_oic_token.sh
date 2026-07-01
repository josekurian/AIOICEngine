#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
source "$ROOT_DIR/.env"
: "${OIC_TOKEN_URL:?OIC_TOKEN_URL is required}"
: "${OIC_CLIENT_ID:?OIC_CLIENT_ID is required}"
: "${OIC_CLIENT_SECRET:?OIC_CLIENT_SECRET is required}"
: "${OIC_SCOPE:?OIC_SCOPE is required}"
BASIC="$(printf '%s:%s' "$OIC_CLIENT_ID" "$OIC_CLIENT_SECRET" | base64 | tr -d '\n')"
curl -sS -H "Authorization: Basic $BASIC" \
  -H "Content-Type: application/x-www-form-urlencoded;charset=UTF-8" \
  --request POST "$OIC_TOKEN_URL" \
  -d "grant_type=client_credentials&scope=$OIC_SCOPE" \
  | python3 -c 'import sys,json; print(json.load(sys.stdin)["access_token"])'
