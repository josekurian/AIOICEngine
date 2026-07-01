#!/usr/bin/env python3
import json, sys, pathlib, csv
root=pathlib.Path(sys.argv[1]); (root/'reports').mkdir(exist_ok=True); (root/'samples/output').mkdir(parents=True, exist_ok=True)
rows=[{'PersonNumber':'1001','FirstName':'Ana','LastName':'Lopez','PayrollName':'US Biweekly Payroll','EffectiveDate':'2026-06-01','ChangeType':'NEW_HIRE'},{'PersonNumber':'1002','FirstName':'Raj','LastName':'Mehta','PayrollName':'US Biweekly Payroll','EffectiveDate':'2026-06-01','ChangeType':'UPDATE'}]
with open(root/'samples/output/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
transformed=[{'employeeId':r['PersonNumber'],'name':r['FirstName']+' '+r['LastName'],'payroll':r['PayrollName'],'effectiveDate':r['EffectiveDate'],'changeReason':r['ChangeType']} for r in rows]
(root/'samples/output/target_payload.json').write_text(json.dumps(transformed,indent=2),encoding='utf-8')
report={'sourceCount':len(rows),'targetPayloadCount':len(transformed),'rejectCount':0,'status':'MATCH'}
(root/'reports/mock_e2e_report.json').write_text(json.dumps(report,indent=2),encoding='utf-8'); print(json.dumps(report,indent=2))
