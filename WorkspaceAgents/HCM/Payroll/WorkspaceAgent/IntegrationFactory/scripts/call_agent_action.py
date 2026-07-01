#!/usr/bin/env python3
import json, sys, os, urllib.request
url=os.environ.get('AI_AGENT_RUNTIME_URL','http://127.0.0.1:8091/agent/hcm/integration-factory/run'); action=sys.argv[2]
payload={"requestId":"REQ-"+action,"conversationId":"HCM-FACTORY","action":action,"mode":"ANALYZE_ONLY","payload":{}}
try:
    req=urllib.request.Request(url, data=json.dumps(payload).encode(), headers={'Content-Type':'application/json'}, method='POST')
    print(urllib.request.urlopen(req,timeout=10).read().decode())
except Exception as e: print(json.dumps({"status":"ENDPOINT_NOT_AVAILABLE","error":str(e),"payload":payload},indent=2))
