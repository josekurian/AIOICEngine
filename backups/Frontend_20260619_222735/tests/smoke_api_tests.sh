#!/usr/bin/env bash
set -euo pipefail
BASE_URL="${BASE_URL:-http://localhost:8099}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CATALOG="$ROOT_DIR/public/assets/data/api-catalog.json"

if ! curl -fsS "$BASE_URL" >/dev/null; then
  echo "Frontend/mock server not reachable at $BASE_URL"
  echo "Start it with: ./run_frontend.sh"
  exit 1
fi

CATALOG_PATH="$CATALOG" BASE_URL="$BASE_URL" python3 - <<'PYTEST'
import json, subprocess, sys, os
catalog=json.load(open(os.environ.get('CATALOG_PATH', 'public/assets/data/api-catalog.json'))) if os.path.exists(os.environ.get('CATALOG_PATH', 'public/assets/data/api-catalog.json')) else json.load(open('$CATALOG'))
base=os.environ.get('BASE_URL','$BASE_URL').rstrip('/')
failed=[]
for api in catalog:
    path=api['path'].replace('{flowInstanceId}','300100987654321')
    url=base+path
    if api['method']=='GET':
        cmd=['curl','-fsS','-X','GET',url]
    else:
        cmd=['curl','-fsS','-X',api['method'],url,'-H','Content-Type: application/json','-d',json.dumps(api.get('request',{}))]
    p=subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode!=0:
        failed.append((api['id'], p.stderr.strip()))
    else:
        try: json.loads(p.stdout)
        except Exception: failed.append((api['id'], 'Non-JSON response'))
if failed:
    print('FAILED')
    for f in failed: print(f)
    sys.exit(1)
print(f'PASSED: {len(catalog)} API smoke tests')
PYTEST
