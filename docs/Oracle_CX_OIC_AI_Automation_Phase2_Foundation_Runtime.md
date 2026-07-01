# Oracle CX OIC AI Automation Phase 2 Foundation Runtime

## Scope

Phase 2 implements the dry-run foundation runtime for Oracle CX automation. It does not connect to a live Oracle tenant yet. It provides the contract and local behavior needed to validate routing, governance, approval evidence, and observability before real OIC integrations are activated.

## Runtime Entry Point

`POST /agent/aioic/run`

The runtime accepts the standard AIOICEngine request shape and recognizes CX requests when the payload includes `scope: cx_phase2_runtime`, a `CX-WF-###` workflow id, or a `CX-AGT-###` agent id.

## Implemented Components

- CX runtime contract: `config/cx_phase2_runtime_contract.json`
- CX governance policy: `config/cx_governance_policies.json`
- Approval queue contract: `approvals/cx_approval_contract.json`
- Observability event schema: `observability/cx_observability_event_schema.json`
- Local runtime behavior: `scripts/mock_aioicengine.py`
- Smoke test runner: `scripts/test_cx_phase2_runtime.py`

## Runtime Behavior

1. Validate the incoming wrapper request.
2. Resolve workflow, agent, supervisor workspace, and primary OIC tools from `config/cx_oic_ai_automation_catalog.json`.
3. Apply governance policy from `config/cx_governance_policies.json`.
4. Return one of three statuses:
   - `MOCK_COMPLETED` for read-only or draft requests.
   - `MOCK_APPROVAL_REQUIRED` when the request needs human approval.
   - `MOCK_BLOCKED` when the requested execution mode violates policy.
5. Write observability events to `observability/events/cx_runtime_events.jsonl`.
6. Write approval requests to `approvals/queue/cx_approval_requests.jsonl` when required.

## Smoke Payloads

- `tests/payloads/CX_PHASE2_FOUNDATION_RUNTIME_ANALYZE.json`
- `tests/payloads/CX_PHASE2_FOUNDATION_RUNTIME_APPROVAL.json`
- `tests/payloads/CX_PHASE2_FOUNDATION_RUNTIME_BLOCKED.json`

## Validation Command

```bash
python3 scripts/test_cx_phase2_runtime.py
```

## Next Phase Entry Criteria

- The runtime can route CX workflow requests using the Phase 1 catalog.
- The runtime can distinguish read-only, approval-required, and blocked requests.
- Approval queue and observability event files are generated locally.
- API contract documents the CX route, policy, and approval response fields.
