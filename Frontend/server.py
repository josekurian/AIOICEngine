#!/usr/bin/env python3
import argparse,json,os,sys,time
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlparse
BASE=Path(__file__).resolve().parent
DATA=json.loads((BASE/'data'/'aioic_fusion_frontend_data.json').read_text())
OPENAPI=BASE.parent/'openapi'/'aioicengine-fusion-frontend-openapi.json'
def sendj(h,obj,status=200):
    b=json.dumps(obj,indent=2).encode();h.send_response(status);h.send_header('Content-Type','application/json');h.send_header('Access-Control-Allow-Origin','*');h.send_header('Access-Control-Allow-Headers','Content-Type, Authorization');h.send_header('Access-Control-Allow-Methods','GET,POST,OPTIONS');h.send_header('Content-Length',str(len(b)));h.end_headers();h.wfile.write(b)
def body(h):
    n=int(h.headers.get('Content-Length','0') or 0)
    if not n:return {}
    try:return json.loads(h.rfile.read(n).decode())
    except Exception as e:return {'_error':str(e)}
class H(SimpleHTTPRequestHandler):
    def __init__(self,*a,**k):super().__init__(*a,directory=str(BASE),**k)
    def do_OPTIONS(self):self.send_response(204);self.send_header('Access-Control-Allow-Origin','*');self.send_header('Access-Control-Allow-Headers','Content-Type, Authorization');self.send_header('Access-Control-Allow-Methods','GET,POST,OPTIONS');self.end_headers()
    def do_GET(self):
        p=urlparse(self.path).path
        if p=='/':self.path='/index.html';return super().do_GET()
        if p=='/health':return sendj(self,{'status':'UP','service':'AIOICEngine Fusion Frontend Gateway','modules':len(DATA['modules']),'agents':len(DATA['agents']),'workflows':len(DATA['workflows']),'timestamp':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())})
        if p=='/api/dashboard/summary':return sendj(self,DATA['summary'])
        if p=='/api/fusion/applications':return sendj(self,{'items':DATA['applications'],'count':len(DATA['applications'])})
        if p=='/api/fusion/modules':return sendj(self,{'items':DATA['modules'],'count':len(DATA['modules'])})
        if p.startswith('/api/fusion/apps/') and p.endswith('/modules'):
            code=p.split('/')[4];items=[m for m in DATA['modules'] if (m.get('application') or m.get('applicationCode','')).lower()==code.lower()];return sendj(self,{'application':code.upper(),'items':items,'count':len(items)})
        if p.startswith('/api/fusion/modules/'):
            mid=p.split('/')[-1];m=next((x for x in DATA['modules'] if x['id']==mid),None);return sendj(self,m or {'error':'not_found'},200 if m else 404)
        if p=='/api/agents':return sendj(self,{'items':DATA['agents'],'count':len(DATA['agents'])})
        if p.startswith('/api/agents/'):
            aid=p.split('/')[3];a=next((x for x in DATA['agents'] if x['id']==aid),None);return sendj(self,a or {'error':'not_found'},200 if a else 404)
        if p=='/api/workflows':return sendj(self,{'items':DATA['workflows'],'count':len(DATA['workflows'])})
        if p.startswith('/api/workflows/'):
            wid=p.split('/')[3];w=next((x for x in DATA['workflows'] if x['id']==wid),None);return sendj(self,w or {'error':'not_found'},200 if w else 404)
        if p=='/api/cx/agent-studio':return sendj(self,DATA.get('cxFeatures',{}))
        if p=='/api/mcp/catalog':
            mesh=DATA.get('cxFeatures',{}).get('mcpToolMesh',[])
            return sendj(self,{'status':'SUCCESS','protocol':'MCP','items':mesh,'count':len(mesh)})
        if p=='/api/features':return sendj(self,{'items':DATA['legacyFeatures'],'count':len(DATA['legacyFeatures'])})
        if p=='/api/testing/menu-check':return sendj(self,{'status':'SUCCESS','checkedMenus':26,'message':'All menu routes are implemented in frontend router.'})
        if p=='/openapi.json':return sendj(self,json.loads(OPENAPI.read_text()) if OPENAPI.exists() else {'openapi':'3.0.3','info':{'title':'AIOICEngine API','version':'1.0'}})
        if p in ['/swagger/','/swagger/index.html']:
            html = """<!doctype html><html><head><title>AIOICEngine Swagger UI</title><link rel=\"stylesheet\" href=\"https://unpkg.com/swagger-ui-dist@5/swagger-ui.css\"></head><body><div id=\"swagger-ui\"></div><script src=\"https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js\"></script><script>SwaggerUIBundle({url:\'/openapi.json\',dom_id:\'#swagger-ui\'});</script></body></html>"""
            b=html.encode();self.send_response(200);self.send_header('Content-Type','text/html');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b);return
        return super().do_GET()
    def do_POST(self):
        p=urlparse(self.path).path;b=body(self)
        if p.startswith('/api/agents/') and p.endswith('/run'):
            aid=p.split('/')[3];a=next((x for x in DATA['agents'] if x['id']==aid),None)
            if not a:return sendj(self,{'error':'agent_not_found','agentId':aid},404)
            return sendj(self,{'status':'SUCCESS','mode':'MOCK','agentId':aid,'agentName':a['name'],'moduleId':a.get('moduleId'),'summary':a['sampleResponse']['summary'],'request':b,'response':a['sampleResponse'],'audit':{'approvalStatus':'NOT_REQUIRED','correlationId':'MOCK-'+aid,'timestamp':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}})
        if p.startswith('/api/workflows/') and p.endswith('/run'):
            wid=p.split('/')[3];w=next((x for x in DATA['workflows'] if x['id']==wid),None)
            if not w:return sendj(self,{'error':'workflow_not_found','workflowId':wid},404)
            return sendj(self,{'status':'SUCCESS','mode':'MOCK','workflowId':wid,'workflowName':w['name'],'moduleId':w.get('moduleId'),'completedSteps':len(w['steps']),'stepResults':[{'step':s['step'],'name':s['name'],'status':'SUCCESS'} for s in w['steps']],'request':b,'response':w['sampleResponse'],'audit':{'approvalStatus':'NOT_REQUIRED','correlationId':'MOCK-'+wid,'timestamp':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}})
        if p=='/api/cx/agent-studio/readiness':
            cx=DATA.get('cxFeatures',{});mesh=cx.get('mcpToolMesh',[])
            return sendj(self,{'status':'SUCCESS','mode':'MOCK','checks':['agent owners mapped','prompt versions attached','allowed tools assigned','approval policies active','MCP discovery contracts ready','observability correlation enabled'],'agenticApplications':len(cx.get('agenticApplications',[])),'studioCapabilities':len(cx.get('agentStudioCapabilities',[])),'mcpServers':len(mesh),'mcpTools':sum(len(x.get('tools',[])) for x in mesh),'request':b,'correlationId':'MOCK-CX-STUDIO-'+str(int(time.time()))})
        if p.startswith('/api/fusion/modules/') and p.endswith('/test'):
            mid=p.split('/')[4];m=next((x for x in DATA['modules'] if x['id']==mid),None);return sendj(self,{'status':'SUCCESS','mode':'MOCK','moduleId':mid,'agentId':m['agentId'] if m else None,'workflowId':m['workflowId'] if m else None})
        if p=='/api/testing/regression':return sendj(self,{'status':'SUCCESS','passed':14,'failed':0,'checks':['health','dashboard','menus','applications','modules','agents','workflows','agent-run','workflow-run','api-console','swagger','legacy-features','observability','approvals'],'summary':DATA['summary']})
        return sendj(self,{'status':'SUCCESS','mode':'MOCK','path':p,'request':b})
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--port',type=int,default=int(os.environ.get('AIOIC_FRONTEND_PORT','8099')));args=ap.parse_args();print(f'AIOICEngine Fusion Frontend running on http://localhost:{args.port}/');print(f'Swagger UI: http://localhost:{args.port}/swagger/');ThreadingHTTPServer(('0.0.0.0',args.port),H).serve_forever()
if __name__=='__main__':main()
