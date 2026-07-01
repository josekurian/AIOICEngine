#!/usr/bin/env python3
import argparse, csv, json
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); args=ap.parse_args(); root=Path(args.root)
    src=root/'output/extracts/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.csv'
    if not src.exists(): raise SystemExit('Run download-output first')
    with src.open() as f:
        rows=list(csv.DictReader(f))
    output={'sourceFile':str(src), 'recordCount':len(rows), 'employees':rows}
    out=root/'output/transformed/target_payroll_extract.json'; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(output, indent=2))
    print(f'Wrote transformed output: {out}')
if __name__=='__main__': main()
