#!/usr/bin/env python3
import argparse, json, os, csv
from pathlib import Path
from datetime import datetime

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2))

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); ap.add_argument('--tool', required=True, choices=['submit','monitor','download','deliver','retry'])
    args=ap.parse_args(); root=Path(args.root); mode=os.environ.get('AIOIC_RUN_MODE','MOCK')
    trace=os.environ.get('TRACE_ID_PREFIX','AIOIC')+'-'+datetime.utcnow().strftime('%Y%m%d%H%M%S')
    if args.tool=='submit':
        res={'status':'SUBMITTED','mode':mode,'traceId':trace,'flowInstanceName':'AIOIC_PAYROLL_EXTRACT_MOCK_RUN','flowInstanceId':'MOCK-FLOW-10001','message':'Mock extract submit completed'}
        path=root/'output/extracts/submit_result.json'; write_json(path, res)
    elif args.tool=='monitor':
        res={'status':'COMPLETED','traceId':trace,'flowInstanceId':'MOCK-FLOW-10001','taskStatuses':[{'task':'Generate Extract','status':'COMPLETED'},{'task':'Delivery','status':'COMPLETED'}]}
        path=root/'output/extracts/monitor_result.json'; write_json(path, res)
    elif args.tool=='download':
        csv_path=root/'output/extracts/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.csv'
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        rows=[['PersonNumber','AssignmentNumber','PayrollName','EffectiveDate','ChangeType','RegularEarnings'],['100001','E100001','US Biweekly Payroll','2026-06-15','UPDATE','2500.00'],['100002','E100002','US Biweekly Payroll','2026-06-15','NEW','3100.00']]
        with csv_path.open('w', newline='') as f: csv.writer(f).writerows(rows)
        res={'status':'DOWNLOADED','file':str(csv_path),'recordCount':2,'traceId':trace}
        path=root/'output/extracts/download_result.json'; write_json(path, res)
    elif args.tool=='deliver':
        transformed=root/'output/transformed/target_payroll_extract.json'
        res={'status':'DELIVERED_MOCK','target':'mock','input':str(transformed),'acceptedCount':2,'rejectedCount':0,'traceId':trace}
        path=root/'output/delivery/delivery_result.json'; write_json(path, res)
    elif args.tool=='retry':
        res={'status':'RETRY_SUBMITTED_MOCK','attempt':1,'traceId':trace}
        path=root/'output/extracts/retry_result.json'; write_json(path, res)
    print(json.dumps(res, indent=2))
if __name__=='__main__': main()
