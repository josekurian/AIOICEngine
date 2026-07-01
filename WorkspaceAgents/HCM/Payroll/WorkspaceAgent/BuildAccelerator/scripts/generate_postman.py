#!/usr/bin/env python3
import argparse, json
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); args=ap.parse_args(); root=Path(args.root)
    contracts=json.loads((root/'integrations/oic_tool_contracts/oic_extract_tool_contracts.json').read_text())
    items=[]
    for t in contracts['tools']:
        payload_path=root/'tests/payloads'/t['request']
        body=payload_path.read_text() if payload_path.exists() else '{}'
        url='{{'+t['endpointEnv']+'}}'
        items.append({
          'name': t['name'],
          'request': {'method':t['method'], 'header':[{'key':'Content-Type','value':'application/json'},{'key':'Authorization','value':'Bearer {{access_token}}'}], 'url': url, 'body': {'mode':'raw','raw':body}}
        })
    collection={'info':{'name':'AIOIC HCM Payroll Build Accelerator','schema':'https://schema.getpostman.com/json/collection/v2.1.0/collection.json'}, 'item':items}
    out=root/'postman/AIOIC_HCM_Payroll_Build_Accelerator.postman_collection.json'; out.write_text(json.dumps(collection, indent=2))
    print(f'Wrote {out}')
if __name__=='__main__': main()
