#!/usr/bin/env python3
import json, sys, pathlib
root=pathlib.Path(sys.argv[1]); projects=json.load(open(root/'config/projects.json')); ints=json.load(open(root/'config/integration_catalog.json'))
for p in projects:
    pdir=root/'integrations/projects'/p['projectCode']
    for sub in ['integrations','packages','mappings','tests','docs','exports']: (pdir/sub).mkdir(parents=True, exist_ok=True)
    (pdir/'README.md').write_text(f"# {p['projectName']}\n\n{p['purpose']}\n",encoding='utf-8')
    (pdir/'integrations/manifest.json').write_text(json.dumps([i for i in ints if i['projectCode']==p['projectCode']],indent=2),encoding='utf-8')
print(f'Scaffolded {len(projects)} project folders')
