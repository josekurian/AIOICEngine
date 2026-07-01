#!/usr/bin/env python3
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
infile = root / 'metadata' / 'oic' / 'discovery_sample.json'
outfile = root / 'metadata' / 'normalized' / 'metadata.jsonl'
outfile.parent.mkdir(parents=True, exist_ok=True)

data = json.loads(infile.read_text()) if infile.exists() else {}
with outfile.open('w') as f:
    for kind, items in data.items():
        if not isinstance(items, list):
            continue
        for item in items:
            if isinstance(item, dict):
                f.write(json.dumps({'kind': kind, **item}) + '\n')
            else:
                f.write(json.dumps({'kind': kind, 'value': item}) + '\n')
print(f'Wrote {outfile}')
