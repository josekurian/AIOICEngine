#!/usr/bin/env python3
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

HOST = os.getenv('MOCK_HOST', '127.0.0.1')
PORT = int(os.getenv('MOCK_PORT', '8088'))
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = PROJECT_ROOT / 'config' / 'cx_oic_ai_automation_catalog.json'
POLICY_PATH = PROJECT_ROOT / 'config' / 'cx_governance_policies.json'
AGENT_ENABLEMENT_PATH = PROJECT_ROOT / 'config' / 'cx_phase6_agent_enablement.json'
WAVE_CONFIG_PATHS = [
    PROJECT_ROOT / 'config' / 'cx_phase3_wave1_integrations.json',
    PROJECT_ROOT / 'config' / 'cx_phase4_wave2_integrations.json',
    PROJECT_ROOT / 'config' / 'cx_phase5_wave3_integrations.json',
]
APPROVAL_QUEUE = PROJECT_ROOT / 'approvals' / 'queue' / 'cx_approval_requests.jsonl'
EVENT_STREAM = PROJECT_ROOT / 'observability' / 'events' / 'cx_runtime_events.jsonl'


def now():
    return datetime.now(timezone.utc).isoformat()


def load_json(path, default):
    try:
        return json.loads(path.read_text())
    except Exception:
        return default


def append_jsonl(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as handle:
        handle.write(json.dumps(record, sort_keys=True) + '\n')


def find_by_id(items, item_id):
    for item in items:
        if item.get('id') == item_id:
            return item
    return None


def build_cx_route(req):
    catalog = load_json(CATALOG_PATH, {})
    payload = req.get('payload') or {}
    workflows = catalog.get('workflows', [])
    agents = catalog.get('agents', [])
    integrations = catalog.get('integrations', [])

    workflow_id = payload.get('workflowId') or payload.get('workflow') or 'CX-WF-001'
    workflow = find_by_id(workflows, workflow_id) or (workflows[0] if workflows else {})
    agent_id = payload.get('agentId') or workflow.get('agentId') or 'CX-AGT-001'
    agent = find_by_id(agents, agent_id) or {}
    tool_ids = workflow.get('primaryOicTools', [])
    tools = [item for item in integrations if item.get('id') in tool_ids]
    supervisor = agent.get('supervisorWorkspace') or workflow.get('supervisor') or 'CX Automation Supervisor'

    return {
        'scope': payload.get('scope') or 'cx_phase2_runtime',
        'workflowId': workflow.get('id') or workflow_id,
        'workflowName': workflow.get('name') or 'Unknown CX workflow',
        'agentId': agent.get('id') or agent_id,
        'agentName': agent.get('name') or 'Unknown CX agent',
        'supervisorWorkspace': supervisor,
        'primaryOicTools': tool_ids,
        'oicIntegrations': [
            {
                'id': item.get('id'),
                'name': item.get('name'),
                'integrationCode': item.get('integrationCode'),
                'status': item.get('status'),
            }
            for item in tools
        ],
        'workflowRequiresApproval': bool(workflow.get('requiresApproval')),
    }


def get_agent_profile(agent_id):
    config = load_json(AGENT_ENABLEMENT_PATH, {})
    for agent in config.get('agents', []):
        if agent.get('id') == agent_id:
            return agent
    return None


def nested_value(data, dotted_key):
    value = data
    for part in dotted_key.split('.'):
        if not isinstance(value, dict):
            return None
        value = value.get(part)
    return value


def execute_wave1_integrations(req, route):
    specs = {}
    spec_sources = {}
    for config_path in WAVE_CONFIG_PATHS:
        config = load_json(config_path, {})
        for item in config.get('integrations', []):
            specs[item.get('id')] = item
            spec_sources[item.get('id')] = str(config_path.relative_to(PROJECT_ROOT))
    payload = req.get('payload') or {}
    integration_payload = payload.get('integrationPayload') or {}
    results = []

    for tool_id in route.get('primaryOicTools', []):
        spec = specs.get(tool_id)
        if not spec:
            continue

        missing = []
        if integration_payload:
            for field in spec.get('requiredFields', []):
                if nested_value(integration_payload, field) in (None, '', []):
                    missing.append(field)

        result_status = 'DRY_RUN_READY' if not missing else 'DRY_RUN_VALIDATION_WARNING'
        if spec.get('riskLevel') == 'WRITE_RISK':
            result_status = 'DRY_RUN_APPROVAL_CONTROLLED' if not missing else result_status

        results.append({
            'integrationId': spec.get('id'),
            'integrationCode': spec.get('integrationCode'),
            'name': spec.get('name'),
            'operation': spec.get('operation'),
            'canonicalObject': spec.get('canonicalObject'),
            'restPath': spec.get('restPath'),
            'riskLevel': spec.get('riskLevel'),
            'status': result_status,
            'missingRequiredFields': missing,
            'businessIdentifiers': spec.get('businessIdentifiers', []),
            'mapping': spec.get('mapping', {}),
            'validations': spec.get('validations', []),
            'dryRunResponse': spec.get('dryRunResponse', {}),
            'contractSource': spec_sources.get(tool_id),
        })

    return results


def evaluate_policy(req, route):
    policy = load_json(POLICY_PATH, {})
    mode = req.get('mode') or 'ANALYZE_ONLY'
    risk = req.get('riskLevel') or 'READ_ONLY'
    payload = req.get('payload') or {}
    requested_action = (payload.get('requestedAction') or req.get('userprompt') or '').lower()
    reasons = []
    blocked = False

    mode_policy = (policy.get('modePolicy') or {}).get(mode, {})
    approval_required = bool(mode_policy.get('approvalRequired'))

    if risk in ('WRITE_RISK', 'CRITICAL'):
        approval_required = True
        reasons.append(f'Risk level {risk} requires approval.')

    if route.get('workflowRequiresApproval') and mode not in ('ANALYZE_ONLY', 'SUGGEST_ACTION', 'CREATE_DRAFT'):
        approval_required = True
        reasons.append(f"Workflow {route.get('workflowId')} is approval controlled in {mode} mode.")

    for term in policy.get('approvalRequiredFor', []):
        if term in requested_action:
            approval_required = True
            reasons.append(f'Requested action matched approval policy: {term}.')

    if route.get('workflowRequiresApproval') and mode == 'AUTO_EXECUTE_LOW_RISK':
        blocked = True
        approval_required = True
        reasons.append('Approval-controlled CX workflow cannot run in AUTO_EXECUTE_LOW_RISK mode.')

    if not reasons:
        reasons.append('Read-only or draft CX runtime request allowed under Phase 2 policy.')

    if blocked:
        decision = 'BLOCK'
        recommended = 'Switch to SUBMIT_WITH_APPROVAL or ANALYZE_ONLY and include approval evidence.'
    elif approval_required:
        decision = 'APPROVAL_REQUIRED'
        recommended = 'Create approval request and wait for human decision before any write action.'
    else:
        decision = 'ALLOW'
        recommended = 'Return grounded dry-run result with route and evidence.'

    return {
        'decision': decision,
        'approvalRequired': approval_required,
        'blocked': blocked,
        'reasons': reasons,
        'recommendedNextAction': recommended,
    }


def create_approval(req, route, policy_decision, correlation_id):
    approval_id = f"CX-APR-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}-{uuid4().hex[:8].upper()}"
    payload = req.get('payload') or {}
    approval = {
        'approvalId': approval_id,
        'requestId': req.get('requestId', 'MOCK-REQ'),
        'conversationId': req.get('conversationId', 'MOCK-CONV'),
        'workflowId': route.get('workflowId'),
        'agentId': route.get('agentId'),
        'requestedAction': payload.get('requestedAction') or req.get('userprompt'),
        'riskLevel': req.get('riskLevel') or 'READ_ONLY',
        'mode': req.get('mode') or 'ANALYZE_ONLY',
        'reasons': policy_decision.get('reasons', []),
        'evidence': {
            'supervisorWorkspace': route.get('supervisorWorkspace'),
            'primaryOicTools': route.get('primaryOicTools'),
            'businessObject': req.get('businessObject'),
            'sourceObjectId': payload.get('sourceObjectId'),
            'customerId': payload.get('customerId'),
            'correlationId': correlation_id,
        },
        'status': 'PENDING_APPROVAL',
        'createdAt': now(),
    }
    append_jsonl(APPROVAL_QUEUE, approval)
    return approval_id


def write_cx_event(req, route, policy_decision, status, approval_id, correlation_id):
    event_type = 'CX_RUNTIME_REQUEST_EVALUATED'
    if status == 'MOCK_APPROVAL_REQUIRED':
        event_type = 'CX_APPROVAL_REQUEST_CREATED'
    elif status == 'MOCK_BLOCKED':
        event_type = 'CX_RUNTIME_REQUEST_BLOCKED'
    event = {
        'eventId': f"CX-EVT-{uuid4().hex.upper()}",
        'eventType': event_type,
        'timestamp': now(),
        'requestId': req.get('requestId', 'MOCK-REQ'),
        'conversationId': req.get('conversationId', 'MOCK-CONV'),
        'capabilityCode': req.get('capabilityCode') or 'UNKNOWN',
        'mode': req.get('mode') or 'ANALYZE_ONLY',
        'status': status,
        'workflowId': route.get('workflowId'),
        'agentId': route.get('agentId'),
        'supervisorWorkspace': route.get('supervisorWorkspace'),
        'primaryOicTools': route.get('primaryOicTools', []),
        'approvalRequired': policy_decision.get('approvalRequired', False),
        'approvalId': approval_id,
        'policyDecision': policy_decision.get('decision'),
        'correlationId': correlation_id,
    }
    append_jsonl(EVENT_STREAM, event)


def is_cx_request(req):
    payload = req.get('payload') or {}
    return (
        str(payload.get('scope', '')).startswith('cx_')
        or str(payload.get('workflowId', '')).startswith('CX-WF-')
        or str(payload.get('agentId', '')).startswith('CX-AGT-')
        or str(req.get('businessObject', '')).startswith('CX ')
    )


def process_cx_request(req):
    route = build_cx_route(req)
    agent_profile = get_agent_profile(route.get('agentId'))
    policy_decision = evaluate_policy(req, route)
    dry_run_results = execute_wave1_integrations(req, route)
    correlation_id = (req.get('payload') or {}).get('correlationId') or f"CX-CORR-{uuid4().hex[:12].upper()}"
    approval_id = None

    if policy_decision.get('blocked'):
        status = 'MOCK_BLOCKED'
    elif policy_decision.get('approvalRequired'):
        status = 'MOCK_APPROVAL_REQUIRED'
        approval_id = create_approval(req, route, policy_decision, correlation_id)
    else:
        status = 'MOCK_COMPLETED'

    write_cx_event(req, route, policy_decision, status, approval_id, correlation_id)

    evidence = [
        {
            'type': 'CATALOG_ROUTE',
            'source': str(CATALOG_PATH.relative_to(PROJECT_ROOT)),
            'workflowId': route.get('workflowId'),
            'agentId': route.get('agentId'),
            'primaryOicTools': route.get('primaryOicTools'),
        },
        {
            'type': 'GOVERNANCE_POLICY',
            'source': str(POLICY_PATH.relative_to(PROJECT_ROOT)),
            'decision': policy_decision.get('decision'),
            'reasons': policy_decision.get('reasons'),
        },
        {
            'type': 'OBSERVABILITY',
            'source': str(EVENT_STREAM.relative_to(PROJECT_ROOT)),
            'correlationId': correlation_id,
        },
    ]
    if dry_run_results:
        evidence.append(
            {
                'type': 'CX_INTEGRATION_CONTRACT',
                'source': sorted({item.get('contractSource') for item in dry_run_results if item.get('contractSource')}),
                'integrationIds': [item.get('integrationId') for item in dry_run_results],
            }
        )
    if agent_profile:
        evidence.append(
            {
                'type': 'PHASE6_AGENT_PROFILE',
                'source': str(AGENT_ENABLEMENT_PATH.relative_to(PROJECT_ROOT)),
                'agentId': agent_profile.get('id'),
                'promptTemplateId': agent_profile.get('promptTemplateId'),
                'assistant': (agent_profile.get('assistant') or {}).get('name'),
                'subAgents': [item.get('name') for item in agent_profile.get('subAgents', [])],
            }
        )
    if approval_id:
        evidence.append(
            {
                'type': 'APPROVAL_REQUEST',
                'source': str(APPROVAL_QUEUE.relative_to(PROJECT_ROOT)),
                'approvalId': approval_id,
            }
        )

    return {
        'requestId': req.get('requestId', 'MOCK-REQ'),
        'conversationId': req.get('conversationId', 'MOCK-CONV'),
        'capabilityCode': req.get('capabilityCode') or 'UNKNOWN',
        'status': status,
        'summary': f"CX Phase 2 runtime routed {route.get('workflowId')} to {route.get('agentName')} in {req.get('mode', 'ANALYZE_ONLY')} mode.",
        'recommendedNextAction': policy_decision.get('recommendedNextAction'),
        'approvalRequired': policy_decision.get('approvalRequired', False),
        'approvalId': approval_id,
        'route': route,
        'agentProfile': agent_profile,
        'policyDecision': policy_decision,
        'dryRunIntegrationResults': dry_run_results,
        'evidence': evidence,
        'agentActions': [
            'Validated CX wrapper request shape',
            'Resolved CX workflow, agent, supervisor, and OIC tool route',
            'Loaded Phase 6 agent profile, assistant, sub-agents, prompt, and tool bindings',
            'Loaded CX integration contracts and generated dry-run tool results',
            'Applied CX governance policy',
            'Created approval record when required',
            'Wrote CX observability event',
        ],
        'timestamp': now(),
    }

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, data):
        body = json.dumps(data, indent=2).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ('/health', '/agent/aioic/health'):
            self._send(200, {
                'status': 'OK',
                'service': 'mock-aioicengine',
                'phase2CxRuntime': True,
                'timestamp': now(),
            })
            return
        self._send(404, {'status': 'ERROR', 'message': 'not found'})

    def do_POST(self):
        length = int(self.headers.get('Content-Length', '0'))
        raw = self.rfile.read(length).decode('utf-8')
        try:
            req = json.loads(raw or '{}')
        except Exception as e:
            self._send(400, {'status': 'ERROR', 'message': f'invalid JSON: {e}'})
            return

        if is_cx_request(req):
            self._send(200, process_cx_request(req))
            return

        cap = req.get('capabilityCode') or 'UNKNOWN'
        risk = req.get('riskLevel') or 'READ_ONLY'
        mode = req.get('mode') or 'ANALYZE_ONLY'
        approval = risk in ('WRITE_RISK', 'CRITICAL') or mode in ('SUBMIT_WITH_APPROVAL',)
        self._send(200, {
            'requestId': req.get('requestId', 'MOCK-REQ'),
            'conversationId': req.get('conversationId', 'MOCK-CONV'),
            'capabilityCode': cap,
            'status': 'MOCK_COMPLETED' if not approval else 'MOCK_APPROVAL_REQUIRED',
            'summary': f'Mock AIOICEngine processed {cap} in {mode} mode.',
            'approvalRequired': approval,
            'agentActions': [
                'Validated request schema',
                'Selected primary agent',
                'Applied guardrail policy',
                'Generated mock response'
            ],
            'timestamp': datetime.now(timezone.utc).isoformat()
        })

if __name__ == '__main__':
    print(f'Mock AIOICEngine listening on http://{HOST}:{PORT}')
    HTTPServer((HOST, PORT), Handler).serve_forever()
