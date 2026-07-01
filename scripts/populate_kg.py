#!/usr/bin/env python3
from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
out = root / 'kg' / 'data' / 'graph_seed.jsonl'
out.parent.mkdir(parents=True, exist_ok=True)
seed = [
    {'type':'Agent','id':'ValidationAgent','name':'Validation Agent'},
    {'type':'Capability','id':'PAYROLL_VALIDATION','name':'Payroll Validation'},
    {'type':'Relationship','from':'ValidationAgent','rel':'OWNS_CAPABILITY','to':'PAYROLL_VALIDATION'},
]
with out.open('w') as f:
    for row in seed:
        f.write(json.dumps(row) + '\n')
print(f'Wrote {out}')
