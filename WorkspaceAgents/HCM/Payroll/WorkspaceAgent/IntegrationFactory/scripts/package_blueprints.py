#!/usr/bin/env python3
import json, sys, pathlib, zipfile
root=pathlib.Path(sys.argv[1]); pkgs=json.load(open(root/'config/packages.json')); ints=json.load(open(root/'config/integration_catalog.json'))
out=root/'packages/blueprints'; out.mkdir(parents=True, exist_ok=True)
for pkg in pkgs:
    zpath=out/(pkg['packageName']+'_BLUEPRINT.zip')
    with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('package_manifest.json', json.dumps({**pkg,'note':'Blueprint only, not deployable OIC .par'},indent=2))
        z.writestr('integrations.json', json.dumps([i for i in ints if i['package']==pkg['packageName']],indent=2))
        z.writestr('README.md', '# '+pkg['packageName']+'\n')
print(f'Created {len(pkgs)} blueprint package zips')
