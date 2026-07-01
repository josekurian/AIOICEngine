#!/usr/bin/env python3
import json, pathlib, sys, uuid
root=pathlib.Path(sys.argv[1]); ints=json.load(open(root/'config/integration_catalog.json'))
items=[]
for i in ints:
    body={"requestId":"REQ-"+i['integrationCode'],"conversationId":"HCM-FACTORY-DEMO","action":"DESIGN_OR_RUN_INTEGRATION","integrationCode":i['integrationCode'],"module":i['module'],"mode":"ANALYZE_ONLY","payload":i}
    items.append({"name":i['integrationCode'],"request":{"method":"POST","header":[{"key":"Content-Type","value":"application/json"}],"url":{"raw":"{{AI_AGENT_RUNTIME_URL}}","host":["{{AI_AGENT_RUNTIME_URL}}"]},"body":{"mode":"raw","raw":json.dumps(body,indent=2)}}})
collection={"info":{"name":"AIOICEngine HCM Integration Factory","schema":"https://schema.getpostman.com/json/collection/v2.1.0/collection.json","_postman_id":str(uuid.uuid4())},"item":items}
(root/'postman').mkdir(exist_ok=True); (root/'postman/AIOICEngine_HCM_Integration_Factory.postman_collection.json').write_text(json.dumps(collection,indent=2),encoding='utf-8')
print('Generated Postman collection')
