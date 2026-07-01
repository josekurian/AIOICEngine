#!/usr/bin/env python3
import argparse, json
from pathlib import Path
from datetime import datetime, timezone

MOCK_CATALOG = {
  "generatedAt": None,
  "source": "MOCK",
  "extracts": [
    {"name":"AIOIC Payroll Employee Delta Extract","type":"HCM Extract","delivery":"WebCenter Content","parameters":["Effective Date","Payroll Name","Changes Only"]}
  ],
  "userEntities": [
    {"name":"PER_EXT_PAY_EMPLOYEES_UE","domain":"Core HR/Payroll","primaryKey":"PERSON_ID","dateEffective":True},
    {"name":"PAY_PAYROLL_RELATIONSHIPS_UE","domain":"Payroll","primaryKey":"PAYROLL_RELATIONSHIP_ID","dateEffective":True},
    {"name":"PAY_ELEMENT_ENTRIES_UE","domain":"Payroll","primaryKey":"ELEMENT_ENTRY_ID","dateEffective":True},
    {"name":"PAY_BALANCE_VALUES_UE","domain":"Payroll","primaryKey":"BALANCE_DIMENSION_ID","dateEffective":False}
  ],
  "dbis": [
    {"name":"PER_ASG_ASSIGNMENT_NUMBER","dataType":"TEXT","nullable":False,"contexts":["EFFECTIVE_DATE","HR_ASSIGNMENT_ID"]},
    {"name":"PER_PER_PERSON_NUMBER","dataType":"TEXT","nullable":False,"contexts":["EFFECTIVE_DATE","PERSON_ID"]},
    {"name":"PAY_EARNED_START_DATE","dataType":"DATE","nullable":True,"contexts":["PAYROLL_RELATIONSHIP_ID","EFFECTIVE_DATE"]},
    {"name":"PAY_ASG_REGULAR_EARNINGS_ASG_RUN","dataType":"NUMBER","nullable":True,"contexts":["PAYROLL_ASSIGNMENT_ID","PAYROLL_REL_ACTION_ID"]}
  ],
  "formulaTypes": [
    {"name":"Extract Rule","requiredInputs":["EFFECTIVE_DATE"],"expectedReturns":["RULE_VALUE"]},
    {"name":"Payroll Calculation","requiredInputs":["PAYROLL_RELATIONSHIP_ID"],"expectedReturns":["L_OUTPUT"]},
    {"name":"HCM Data Loader Transformation","requiredInputs":["FileName","FileDiscriminator","LINEREPEATNO"],"expectedReturns":["LINE_OUTPUT"]}
  ],
  "flowPatterns": [
    {"name":"AIOIC Payroll Employee Delta Extract","category":"Extract","parameters":["Effective Date","Payroll Name","Changes Only"]}
  ],
  "payrolls": [{"name":"US Biweekly Payroll","ldg":"US Legislative Data Group","frequency":"Biweekly"}],
  "balances": [{"name":"Gross Earnings","dimension":"Assignment Run"},{"name":"Net Pay","dimension":"Relationship Run"}],
  "elements": [{"name":"Regular Salary","classification":"Standard Earnings"},{"name":"Spot Bonus","classification":"Supplemental Earnings"}]
}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--mode', default='MOCK')
    args=ap.parse_args()
    root=Path(args.root)
    out=root/'metadata/harvested/fusion_hcm_metadata_catalog.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    catalog=MOCK_CATALOG.copy()
    catalog['generatedAt']=datetime.now(timezone.utc).isoformat()
    catalog['source']=args.mode
    out.write_text(json.dumps(catalog, indent=2))
    print(f'Wrote metadata catalog: {out}')
    print('LIVE mode note: replace mock provider in this script with approved HCM REST/HDL/BI/metadata export calls for your environment.')
if __name__=='__main__': main()
