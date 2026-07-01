#!/usr/bin/env python3
import json, os, time
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = os.environ.get('MOCK_HCM_HOST', '127.0.0.1')
PORT = int(os.environ.get('MOCK_HCM_PORT', '8090'))

class Handler(BaseHTTPRequestHandler):
    def _json(self, status, payload):
        body = json.dumps(payload, indent=2).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != '/agent/hcm/run':
            return self._json(404, {'error': 'not_found', 'path': self.path})
        length = int(self.headers.get('Content-Length', '0'))
        raw = self.rfile.read(length)
        try:
            req = json.loads(raw or b'{}')
        except Exception as exc:
            return self._json(400, {'error': 'invalid_json', 'message': str(exc)})
        module = req.get('moduleCode', 'UNKNOWN')
        usecase = req.get('useCaseCode', 'UNKNOWN')
        risk = req.get('riskLevel', 'READ_ONLY')
        mode = req.get('mode', 'ANALYZE_ONLY')
        approval_required = risk == 'WRITE_RISK' or mode in ('SUBMIT_WITH_APPROVAL',)
        response = {
            'requestId': req.get('requestId'),
            'conversationId': req.get('conversationId'),
            'moduleCode': module,
            'useCaseCode': usecase,
            'status': 'APPROVAL_REQUIRED' if approval_required else 'ANALYSIS_COMPLETE',
            'summary': f'Mock HCM agent processed {usecase} for module {module}.',
            'agentActions': [
                'Validated payload contract',
                'Selected module agent',
                'Simulated HCM/OIC tool calls',
                'Generated auditable response'
            ],
            'recommendedNextAction': 'Route to human approval before execution.' if approval_required else 'Review findings and proceed to next test.',
            'timestampUtc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
        }
        self._json(200, response)

    def log_message(self, fmt, *args):
        print('[mock_hcm_agent]', fmt % args)

if __name__ == '__main__':
    print(f'Mock HCM agent listening on http://{HOST}:{PORT}/agent/hcm/run')
    HTTPServer((HOST, PORT), Handler).serve_forever()
