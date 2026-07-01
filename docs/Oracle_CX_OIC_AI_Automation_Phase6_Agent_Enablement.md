# Oracle CX OIC AI Automation Phase 6 Agent and Assistant Enablement

## Scope

Phase 6 configures the 20 CX AI agents, supervisor workspace agents, sub-agents, assistants, prompts, tool bindings, RAG collections, knowledge graph scopes, and runtime guardrails.

## Implemented Artifacts

- Agent configuration: `config/cx_phase6_agent_enablement.json`
- Prompt templates: `config/prompt_templates/cx/*.json`
- Runtime profile support: `scripts/mock_aioicengine.py`
- Smoke test runner: `scripts/test_cx_phase6_agents.py`

## Validation Command

```bash
python3 scripts/test_cx_phase6_agents.py
```

## Agent Inventory

- `CX-AGT-001` Lead Qualification Agent -> `CX-WF-001` using assistant Sales Rep Assistant.
- `CX-AGT-002` Account Contact Steward Agent -> `CX-WF-002` using assistant Data Steward Assistant.
- `CX-AGT-003` Opportunity Architect Agent -> `CX-WF-003` using assistant Sales Manager Assistant.
- `CX-AGT-004` CPQ Quote Builder Agent -> `CX-WF-004` using assistant CPQ Specialist Assistant.
- `CX-AGT-005` Quote to Order Agent -> `CX-WF-005` using assistant Order Desk Assistant.
- `CX-AGT-006` Order Visibility Agent -> `CX-WF-006` using assistant Account Team Assistant.
- `CX-AGT-007` Service Intake Agent -> `CX-WF-007` using assistant Service Rep Assistant.
- `CX-AGT-008` Knowledge Resolution Agent -> `CX-WF-008` using assistant Service Rep Assistant.
- `CX-AGT-009` Entitlement Validation Agent -> `CX-WF-009` using assistant Entitlement Assistant.
- `CX-AGT-010` Field Dispatch Agent -> `CX-WF-010` using assistant Dispatcher Assistant.
- `CX-AGT-011` Service Parts Agent -> `CX-WF-011` using assistant Parts Coordinator Assistant.
- `CX-AGT-012` Subscription Renewal Agent -> `CX-WF-012` using assistant Renewal Assistant.
- `CX-AGT-013` Digital Customer Service Agent -> `CX-WF-013` using assistant Customer Self-Service Assistant.
- `CX-AGT-014` Partner Deal Agent -> `CX-WF-014` using assistant Partner Manager Assistant.
- `CX-AGT-015` Incentive Credit Agent -> `CX-WF-015` using assistant Compensation Analyst Assistant.
- `CX-AGT-016` Customer 360 Agent -> `CX-WF-016` using assistant Account Executive Assistant.
- `CX-AGT-017` CX Data Quality Agent -> `CX-WF-017` using assistant Data Steward Assistant.
- `CX-AGT-018` Commerce Handoff Agent -> `CX-WF-018` using assistant Commerce Ops Assistant.
- `CX-AGT-019` Marketing Lead Nurture Agent -> `CX-WF-019` using assistant Marketing Assistant.
- `CX-AGT-020` CX Integration Reliability Agent -> `CX-WF-020` using assistant Integration Ops Assistant.
