#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
OUT="$ROOT_DIR/reports/resource_configuration_report.md"
mkdir -p "$ROOT_DIR/reports"
python3 - <<PY > "$OUT"
import json
from pathlib import Path
root=Path('$ROOT_DIR')
res=json.load(open(root/'config/package_resource_config.json'))
print('# Package Resource Configuration Report\n')
print('This is a safe dry-run report. Update credentials and secure resources inside OIC according to your security policy.\n')
for section in ['connections','lookups','libraries','certificates','integrationProperties']:
    print(f'## {section}')
    for item in res.get(section, []):
        print(f"- **{item.get('name')}**: {item.get('purpose', item.get('sampleValue',''))}")
        if item.get('properties'):
            print(f"  - Properties: `{json.dumps(item['properties'])}`")
    print()
PY
echo "Created $OUT"
cat "$OUT"
