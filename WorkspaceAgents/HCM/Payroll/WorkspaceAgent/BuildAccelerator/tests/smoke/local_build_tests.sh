#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
python3 -m py_compile "$ROOT_DIR/scripts"/*.py
python3 - "$ROOT_DIR" <<'PY'
from pathlib import Path
import json, xml.etree.ElementTree as ET, sys
root=Path(sys.argv[1])
for p in root.rglob('*.json'):
    json.loads(p.read_text())
ET.parse(root/'samples/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml')
print('Static build tests OK')
PY
