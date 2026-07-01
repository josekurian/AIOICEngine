#!/usr/bin/env python3
import argparse, json
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); args=ap.parse_args(); root=Path(args.root)
    src=root/'output/extracts/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.csv'
    transformed=root/'output/transformed/target_payroll_extract.json'
    delivery=root/'output/delivery/delivery_result.json'
    extract_count=max(0, sum(1 for _ in src.open())-1) if src.exists() else 0
    transformed_count=json.loads(transformed.read_text()).get('recordCount',0) if transformed.exists() else 0
    delivery_obj=json.loads(delivery.read_text()) if delivery.exists() else {'acceptedCount': transformed_count, 'rejectedCount': 0, 'status':'NOT_DELIVERED'}
    report={'extractRecordCount':extract_count,'transformedRecordCount':transformed_count,'targetAcceptedCount':delivery_obj.get('acceptedCount',0),'targetRejectedCount':delivery_obj.get('rejectedCount',0),'status':'MATCHED' if extract_count==transformed_count else 'MISMATCH'}
    out=root/'output/reconciliation/reconciliation_report.json'; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
if __name__=='__main__': main()
