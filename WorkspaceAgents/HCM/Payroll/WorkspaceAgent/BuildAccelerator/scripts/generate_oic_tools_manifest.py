#!/usr/bin/env python3
import argparse, json
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); args=ap.parse_args(); root=Path(args.root)
    contracts=json.loads((root/'integrations/oic_tool_contracts/oic_extract_tool_contracts.json').read_text())
    manifest={'project':'AIOIC HCM Payroll Build Accelerator','tools':[]}
    for t in contracts['tools']:
        manifest['tools'].append({
          'toolCode': 'AIOIC_HCM_EXTRACT_' + t['code'].upper(),
          'displayName': t['name'],
          'risk': t['risk'],
          'oicIntegrationCode': 'AIOIC_HCM_EXTRACT_' + t['code'].upper(),
          'method': t['method'],
          'endpointEnvironmentVariable': t['endpointEnv'],
          'requestPayloadTemplate': 'tests/payloads/' + t['request']
        })
    out=root/'integrations/oic_tool_contracts/generated_oic_tools_manifest.json'
    out.write_text(json.dumps(manifest, indent=2))
    print(f'Wrote {out}')
if __name__=='__main__': main()
