#!/usr/bin/env python3
import json, sys, re
from pathlib import Path
if len(sys.argv) < 4:
    print("Usage: scaffold_payroll_recipe.py <CODE> <recipe|accelerator|technical-accelerator|business-accelerator> <Name...>", file=sys.stderr); sys.exit(1)
code=sys.argv[1].upper(); type_=sys.argv[2]; name=" ".join(sys.argv[3:])
root=Path(__file__).resolve().parents[1]
folder='recipes' if type_ == 'recipe' else 'accelerator_packages'
base=root/folder/code
base.mkdir(parents=True, exist_ok=True)
manifest={"code":code,"type":type_,"name":name,"packageName":"PKG_"+re.sub(r'[^A-Z0-9]+','_',code),"riskLevel":"read-only","purpose":"TODO: describe the payroll automation outcome.","integrations":[],"tools":[],"requiredResources":["connections","lookups","libraries"],"configurationSteps":["Import package","Configure resources","Activate integrations","Run tests"],"testPayloads":[]}
(base/'manifest.json').write_text(json.dumps(manifest, indent=2))
(base/'README.md').write_text(f"# {name}\n\nTODO: describe this {type_}.\n")
print(f"Created {base}")
