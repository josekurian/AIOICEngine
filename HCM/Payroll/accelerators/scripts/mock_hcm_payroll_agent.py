#!/usr/bin/env python3
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from datetime import datetime, timezone

PORT = 8091
RESPONSES = {
    "PAYROLL_PRE_RUN_VALIDATION_RECIPE": {"status":"NEEDS_REVIEW","summary":"Pre-run validation found 3 blockers: missing tax cards, unapproved time cards, and open payroll flow tasks.","recommendedNextAction":"Resolve blockers before Calculate Payroll."},
    "PAYROLL_RECONCILIATION_RECIPE": {"status":"ANALYSIS_COMPLETE","summary":"Payroll reconciliation completed. Two departments exceed variance thresholds due to overtime and bonus elements.","recommendedNextAction":"Review variance report."},
    "PAYROLL_HDL_LOAD_ERROR_TRIAGE_RECIPE": {"status":"DRAFT_READY","summary":"HDL validation draft completed. Potential element eligibility issue found.","recommendedNextAction":"Review draft and approve before load."},
    "PAYROLL_KNOWLEDGEBASE_RAG_RECIPE": {"status":"ANSWER_READY","summary":"RAG search found matching payroll cutoff policy and late correction exception rules.","recommendedNextAction":"Apply cutoff rule or route to payroll manager."},
    "HIRE_TO_PAYROLL_ACCELERATOR": {"status":"NEEDS_REVIEW","summary":"New hire payroll readiness found 2 employees missing payment method setup.","recommendedNextAction":"Complete payment method and tax card setup."},
    "PAYROLL_FAULT_REMEDIATION_ACCELERATOR": {"status":"SUGGEST_ACTION","summary":"Connection timeout likely transient. Safe retry is recommended only if integration is idempotent.","recommendedNextAction":"Request approval for retry or inspect connection health."},
    "PAYROLL_EXECUTIVE_CONTROL_ACCELERATOR": {"status":"ANSWER_READY","summary":"Payroll is not ready for final calculation. 3 blockers and 2 reconciliation warnings remain.","recommendedNextAction":"Payroll manager should review blockers."}
}
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data=json.dumps(body, indent=2).encode()
        self.send_response(code); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(data))); self.send_header('Connection','close'); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        raw=self.rfile.read(int(self.headers.get('Content-Length','0')) or 0)
        try: req=json.loads(raw.decode() or '{}')
        except Exception as exc: self._send(400, {"status":"ERROR","error":"Invalid JSON","detail":str(exc)}); return
        code=req.get('acceleratorCode') or req.get('useCaseCode') or 'UNKNOWN'
        base=RESPONSES.get(code, {"status":"UNKNOWN_ACCELERATOR","summary":f"No mock response configured for {code}.","recommendedNextAction":"Check accelerator catalog."})
        resp={"requestId":req.get('requestId'),"conversationId":req.get('conversationId'),"acceleratorCode":code,"mode":req.get('mode'),"payrollName":req.get('payrollName'),"payPeriod":req.get('payPeriod'),"timestamp":datetime.now(timezone.utc).isoformat(),"agentActions":["Validated request","Selected payroll tools","Applied guardrails","Generated response"],**base}
        self._send(200, resp)
    def log_message(self, fmt, *args): print("%s - %s" % (self.address_string(), fmt%args))
if __name__ == '__main__':
    print(f"Mock HCM Payroll Accelerator endpoint running at http://127.0.0.1:{PORT}/agent/hcm/payroll/accelerator/run")
    ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
