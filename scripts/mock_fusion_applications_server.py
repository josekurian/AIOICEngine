#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import json, os, re, time
CATALOG_PATH = os.path.join(os.path.dirname(__file__), '..', 'config', 'fusion_applications_catalog.json')
with open(CATALOG_PATH, 'r', encoding='utf-8') as f:
    CATALOG = json.load(f)
class Handler(BaseHTTPRequestHandler):
    def _send(self, obj, code=200):
        body=json.dumps(obj, indent=2).encode('utf-8')
        self.send_response(code); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_OPTIONS(self):
        self.send_response(204); self.send_header('Access-Control-Allow-Origin','*'); self.send_header('Access-Control-Allow-Headers','Content-Type,Authorization'); self.send_header('Access-Control-Allow-Methods','GET,POST,OPTIONS'); self.end_headers()
    def do_GET(self):
        p=urlparse(self.path).path
        if p=='/health': return self._send({'status':'UP','service':'AIOICEngine Fusion Applications Mock Server','modules':CATALOG['total_modules'],'timestamp':time.time()})
        if p=='/fusion/apps': return self._send({'applications': list(CATALOG['applications'].keys())})
        if p=='/fusion/modules': return self._send({'total': CATALOG['total_modules'], 'modules': CATALOG['modules']})
        m=re.match(r'^/fusion/modules/([^/]+)$',p)
        if m:
            app=m.group(1).upper(); mods=[x for x in CATALOG['modules'] if x['application'].upper()==app]
            return self._send({'application':app, 'total':len(mods), 'modules':mods})
        return self._send({'error':'not found','path':p},404)
    def do_POST(self):
        p=urlparse(self.path).path
        length=int(self.headers.get('Content-Length','0') or '0')
        body=self.rfile.read(length).decode('utf-8') if length else '{}'
        try: payload=json.loads(body or '{}')
        except Exception: payload={'raw':body}
        m=re.match(r'^/agent/fusion/([^/]+)/([^/]+)/run$',p)
        if m:
            app=m.group(1).upper(); module=m.group(2)
            match=next((x for x in CATALOG['modules'] if x['application'].upper()==app and x['module_slug']==module), None)
            if not match: return self._send({'error':'module not found','application':app,'module':module},404)
            return self._send({'status':'SUCCESS','mode':'MOCK','agent':match['agent_name'],'application':match['application'],'module':match['module'],'action':payload.get('action','RUN'),'summary':'Mock Fusion module agent executed successfully.','toolCalls':['RAG_QUERY','KG_SEARCH','GOVERNANCE_EVALUATE','OBSERVABILITY_LOG'],'approvalRequired':False,'recommendations':['Review generated OIC tool manifest','Load real Fusion module runbooks into RAG','Configure production RBAC and approval thresholds']})
        if p=='/fusion/regression/run-all': return self._send({'status':'SUCCESS','mode':'MOCK','totalModules':CATALOG['total_modules'],'passed':CATALOG['total_modules'],'failed':0})
        return self._send({'error':'not found','path':p},404)
if __name__=='__main__':
    port=int(os.environ.get('AIOIC_FUSION_PORT','8105'))
    print(f'AIOICEngine Fusion Applications mock server on http://127.0.0.1:{port}')
    HTTPServer(('127.0.0.1',port), Handler).serve_forever()
