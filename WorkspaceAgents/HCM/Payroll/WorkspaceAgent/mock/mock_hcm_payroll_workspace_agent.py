#!/usr/bin/env python3
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime

SUBAGENT_BY_ACTION = {
    "CREATE_EXTRACT_DESIGN": "EXTRACT_ARCHITECT_AGENT",
    "VALIDATE_EXTRACT_DESIGN": "EXTRACT_VALIDATION_AGENT",
    "TEST_EXTRACT_RUN": "EXTRACT_RUNTIME_MONITOR_AGENT",
    "MONITOR_EXTRACT_RUN": "EXTRACT_RUNTIME_MONITOR_AGENT",
    "TROUBLESHOOT_EXTRACT_FAILURE": "ERROR_TROUBLESHOOTER_AGENT",
    "GENERATE_FAST_FORMULA": "FAST_FORMULA_AUTHOR_AGENT",
    "VALIDATE_FAST_FORMULA": "FAST_FORMULA_STATIC_ANALYZER_AGENT",
    "TEST_FAST_FORMULA": "FAST_FORMULA_TEST_AGENT",
    "DIAGNOSE_FORMULA_ERROR": "ERROR_TROUBLESHOOTER_AGENT",
    "AUDIT_EXTRACT_AND_FORMULA": "AUDIT_GOVERNANCE_AGENT",
    "RELEASE_WORKSPACE_ARTIFACTS": "RELEASE_AGENT",
    "EXECUTIVE_SUMMARY": "EXECUTIVE_SUMMARY_AGENT",
}
HIGH_RISK = {"TEST_EXTRACT_RUN", "RELEASE_WORKSPACE_ARTIFACTS"}

class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        data = json.dumps(obj, indent=2).encode()
        self.send_response(code)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path.endswith('/health'):
            return self._json(200, {"status":"OK","service":"mock_hcm_payroll_workspace_agent"})
        return self._json(404, {"error":"not found"})
    def do_POST(self):
        if not self.path.endswith('/agent/hcm/payroll/workspace/run'):
            return self._json(404, {"error":"not found"})
        try:
            raw = self.rfile.read(int(self.headers.get('Content-Length','0'))).decode()
            req = json.loads(raw or '{}')
        except Exception as e:
            return self._json(400, {"error": str(e)})
        action = req.get('actionCode','UNKNOWN')
        approval = req.get('approvalStatus','NOT_REQUIRED')
        risk = 'HIGH' if action in HIGH_RISK else 'LOW'
        human = action in HIGH_RISK and approval != 'APPROVED'
        status = 'APPROVAL_REQUIRED' if human else 'ANALYSIS_COMPLETE'
        if action.startswith('VALIDATE'):
            findings = [{"severity":"INFO","code":"STATIC_CHECKS_COMPLETE","message":"Mock validation completed. Replace mock tools with OIC integrations for real checks."}]
        elif action.startswith('TROUBLESHOOT') or action.startswith('DIAGNOSE'):
            findings = [{"severity":"WARNING","code":"LIKELY_CONFIGURATION_OR_DATA_ERROR","message":"Review formula DEFAULT statements, extract delivery credentials, and run diagnostics."}]
        else:
            findings = [{"severity":"INFO","code":"WORKSPACE_PLAN_CREATED","message":"Workspace agent selected sub-agent and generated a safe tool plan."}]
        resp = {
            "requestId": req.get('requestId',''),
            "conversationId": req.get('conversationId',''),
            "actionCode": action,
            "status": status,
            "selectedSubAgent": SUBAGENT_BY_ACTION.get(action, 'WORKSPACE_ROUTER_AGENT'),
            "riskLevel": risk,
            "humanApprovalRequired": human,
            "summary": f"{action} processed by mock Payroll Workspace Agent.",
            "toolPlan": ["SearchKnowledgeBaseTool", "ValidateInputsTool", "CreateAuditEvidenceTool"],
            "findings": findings,
            "recommendedFix": "Use real OIC tools to validate Fusion HCM metadata, compile formula, or retrieve extract diagnostics.",
            "nextActions": ["Review findings", "Approve write-risk actions if needed", "Run real OIC integration tools"],
            "auditEvidence": {"timestamp": datetime.utcnow().isoformat()+"Z", "mock": True}
        }
        return self._json(200, resp)

if __name__ == '__main__':
    host='127.0.0.1'; port=8091
    print(f"Mock HCM Payroll Workspace Agent running at http://{host}:{port}")
    HTTPServer((host,port), Handler).serve_forever()
