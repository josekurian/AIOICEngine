#!/usr/bin/env python3
import json, sys, pathlib, subprocess
root=pathlib.Path(sys.argv[1])
for path in root.rglob('*.json'):
    json.load(open(path,encoding='utf-8'))
for path in root.rglob('*.py'):
    subprocess.run([sys.executable,'-m','py_compile',str(path)],check=True)
print('Validated JSON and Python files')
