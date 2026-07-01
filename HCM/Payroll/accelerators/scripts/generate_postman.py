#!/usr/bin/env python3
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
items=[]
for payload in sorted((root/'payloads').glob('*.json')):
    body=payload.read_text()
    items.append({"name":payload.stem,"request":{"method":"POST","header":[{"key":"Content-Type","value":"application/json"},{"key":"Authorization","value":"Bearer {{oic_access_token}}"}],"url":{"raw":"{{payroll_agent_runtime_url}}","host":["{{payroll_agent_runtime_url}}"]},"body":{"mode":"raw","raw":body,"options":{"raw":{"language":"json"}}}},"event":[{"listen":"test","script":{"type":"text/javascript","exec":["pm.test('Status code is 200', function () { pm.response.to.have.status(200); });","pm.test('Response has status', function () { pm.expect(pm.response.json()).to.have.property('status'); });"]}}]})
collection={"info":{"name":"AIOICEngine HCM Payroll Accelerators","schema":"https://schema.getpostman.com/json/collection/v2.1.0/collection.json"},"item":items}
(root/'postman/HCM_Payroll_Accelerators.postman_collection.json').write_text(json.dumps(collection, indent=2))
env={"name":"AIOICEngine HCM Payroll Accelerators Environment","values":[{"key":"payroll_agent_runtime_url","value":"http://127.0.0.1:8091/agent/hcm/payroll/accelerator/run","enabled":True},{"key":"oic_access_token","value":"","enabled":True}],"_postman_variable_scope":"environment"}
(root/'postman/HCM_Payroll_Accelerators.postman_environment.json').write_text(json.dumps(env, indent=2))
print("Generated Postman collection and environment")
