#!/usr/bin/env python3
import json, sys, pathlib
root=pathlib.Path(sys.argv[1]); mode=sys.argv[2]
if mode=='projects':
    for p in json.load(open(root/'config/projects.json')): print(f"{p['projectCode']} - {p['projectName']}")
elif mode=='integrations':
    for i in json.load(open(root/'config/integration_catalog.json')): print(f"{i['integrationCode']} | {i['module']} | {i['direction']} | {i['pattern']}")
elif mode=='show':
    code=sys.argv[3]
    for i in json.load(open(root/'config/integration_catalog.json')):
        if i['integrationCode']==code: print(json.dumps(i,indent=2)); break
    else: raise SystemExit('Not found: '+code)
