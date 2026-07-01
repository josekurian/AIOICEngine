#!/usr/bin/env python3
import json, sys, pathlib

def validate(spec):
    findings=[]
    required=['extractName','purpose','rootDataGroup','dataGroups','parameters','deliveryOptions','testPlan']
    for key in required:
        if key not in spec:
            findings.append({'severity':'ERROR','code':'MISSING_FIELD','message':f'Missing {key}'})
    if not spec.get('dataGroups'):
        findings.append({'severity':'ERROR','code':'NO_DATA_GROUPS','message':'At least one data group is required.'})
    for dg in spec.get('dataGroups',[]):
        if not dg.get('userEntity'):
            findings.append({'severity':'WARNING','code':'MISSING_USER_ENTITY','message':f"Data group {dg.get('name')} has no userEntity."})
        if not dg.get('records'):
            findings.append({'severity':'WARNING','code':'MISSING_RECORDS','message':f"Data group {dg.get('name')} has no records."})
    if not any(opt.get('encrypted') for opt in spec.get('deliveryOptions',[]) if isinstance(opt,dict)):
        findings.append({'severity':'WARNING','code':'DELIVERY_NOT_ENCRYPTED','message':'No encrypted delivery option found. Use PGP/SFTP or other approved protection for sensitive data.'})
    if 'Effective Date' not in spec.get('parameters',[]):
        findings.append({'severity':'WARNING','code':'NO_EFFECTIVE_DATE_PARAMETER','message':'Consider including Effective Date as a runtime parameter.'})
    return findings

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: extract_design_validator.py <extract_spec.json>')
        sys.exit(2)
    p=pathlib.Path(sys.argv[1])
    result={'file':str(p),'findings':validate(json.loads(p.read_text()))}
    print(json.dumps(result, indent=2))
    sys.exit(1 if any(f['severity']=='ERROR' for f in result['findings']) else 0)
