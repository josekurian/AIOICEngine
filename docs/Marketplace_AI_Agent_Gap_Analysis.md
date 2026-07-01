# Marketplace AI Agent Gap Analysis

Date: 2026-06-29

## Objective

Evaluate gaps between the current AIOICEngine Fusion Apps AI agent catalog and the attached Fusion Applications AI capability notes, then define new Marketplace AI Agent candidates across HCM, SCM, ERP, and CX.

The existing catalog is strong in AP automation, procurement validation, supplier risk, reconciliation, project finance, manufacturing, inventory, payroll, benefits, recruiting screening, employee help desk, and OIC operations. The main gap is not the absence of AI overall. The gap is the shortage of packaged, Marketplace-ready agents for generative narratives, guided journeys, service handoffs, supplier negotiation summaries, and controlled action-taking workflows.

## Gap Summary

| Domain | Existing coverage | Key gaps | Priority |
| --- | --- | --- | --- |
| HCM | Payroll anomaly, benefits eligibility, recruiting screening, employee help desk, HCM document intake | Performance review narratives, candidate feedback summaries, employee goal creation, onboarding concierge, talent next actions, time-off coverage | High |
| SCM | PO matching, requisition validation, sourcing analysis, spend policy, supplier validation, inventory and manufacturing agents | PO synopsis, supplier negotiation summaries, item catalog content generation, real-time procurement policy advisor, quote/order next best action | High |
| ERP | AP automation, GL coding, cash, project costing/billing, executive briefing | Business report narratives, project status narratives, cross-ledger reconciliation resolution, margin/pricing recommendations, cross-finance document routing | Medium-high |
| CX | Collections and customer credit risk | Service request summaries, knowledge article drafts, customer success stories, customer 360 handoff, field service routing | High |

## Marketplace Agent Portfolio

The structured design catalog is in [marketplace_ai_agent_gap_analysis.json](/Users/josekurian/AIOICEngine/config/marketplace_ai_agent_gap_analysis.json).

### P1 Launch Candidates

| Agent | Domain | Type | Why it belongs in Marketplace |
| --- | --- | --- | --- |
| HCM Performance Review Narrative Agent | HCM | Generative | Clear buyer pain, repeatable Fusion HCM objects, low write risk when delivered as draft plus approval. |
| Recruiting Interview Feedback and Next Steps Agent | HCM | Generative | Reduces recruiter cycle time while preserving human review for candidate-facing content. |
| Employee Goal Creation Agent | HCM | Generative + agentic | High-value employee/manager workflow with controlled writeback after approval. |
| HCM Onboarding Journey Concierge Agent | HCM | Agentic | Strong end-to-end journey use case spanning policy, document checks, tasks, and scheduling. |
| Purchase Order Synopsis Agent | SCM | Generative | Easy to package for buyers and suppliers; complements existing PO matching coverage. |
| Supplier Negotiation Summary Agent | SCM | Generative | Strong sourcing differentiation through negotiation, concession, obligation, and risk extraction. |
| Item Catalog Content Generation Agent | SCM | Generative | Scales item master enrichment and improves catalog search and downstream procurement quality. |
| ERP Business Report Narrative Agent | ERP | Generative | Converts raw financial reports into actionable narratives without writeback risk. |
| Project Status Narrative Agent | ERP | Generative | Extends project costing/billing agents into stakeholder-ready reporting. |
| CX Service Request Summary Agent | CX | Generative | Direct handle-time reduction and support handoff value. |
| Knowledge Article Draft Agent | CX | Generative | Converts repeated service issues into self-service content with approval controls. |
| Customer 360 Handoff Assistant | CX | Agentic | Packages support takeover, escalation, and next action around customer context. |

### P2 Expansion Candidates

| Agent | Domain | Type | Marketplace angle |
| --- | --- | --- | --- |
| Time-Off Eligibility and Coverage Advisor | HCM | Agentic | Reduces absence administration friction with policy-grounded recommendations. |
| Real-Time Procurement Policy Advisor | SCM | Agentic | Reduces compliance risk before buying actions are submitted. |
| Reconciliation Resolution Workbench Agent | ERP | Agentic | Targets close-cycle reduction with matching, anomaly triage, and approved adjustment drafts. |
| Margin and Pricing Recommendation Agent | ERP | Predictive + agentic | High business value but requires strict approval and pricing governance. |
| Opportunity Success Story Agent | CX | Generative | Turns successful sales motions into reusable marketing and enablement content. |
| Field Service Route Optimization Agent | CX | Agentic | Operational ROI through routing, priority, cancellation, and SLA optimization. |

## Design Principles

1. Package every agent with a repeatable Fusion object model, not a generic chat experience.
2. Default to read-only or draft generation; require approval for writeback, external communication, pricing, HR-sensitive actions, or schedule changes.
3. Include OIC integration patterns in the listing so customers know what adapters, wrappers, and approvals are needed.
4. Emit observability events with correlation id, Fusion object ids, action type, policy decision, and human approval id.
5. Treat Marketplace agents as productized recipes: sample payloads, KPIs, required privileges, deployment checklist, and rollback behavior must be explicit.

## Recommended Build Sequence

1. Build P1 generative agents first: performance review narrative, PO synopsis, supplier negotiation summary, ERP report narrative, project status narrative, service request summary, and knowledge article draft.
2. Add agentic controls next: onboarding concierge, goal creation, customer 360 handoff, procurement policy advisor, and time-off coverage advisor.
3. Move to high-risk optimization agents last: margin/pricing recommendation, field service route optimization, and reconciliation resolution workbench.
4. For every candidate, generate one `agent_manifest.json`, one sample request, one sample response, one OIC tool manifest, and one smoke test before exposing it as Marketplace-ready.

## Immediate Implementation Backlog

| Backlog item | Output |
| --- | --- |
| Create manifests for all 18 Marketplace agents | Implemented under `agents/enterprise_ai_agents/<AgentName>/agent_manifest.json` |
| Add Marketplace catalog page to frontend | Implemented as `#marketplace` in `Frontend/index.html` and `Frontend/assets/app.js` |
| Add sample payloads | Implemented under `tests/payloads/<CAPABILITY_CODE>.json` |
| Add governance policies | Implemented in `governance/marketplace_ai_agent_policies.json` |
| Add observability schema | Implemented in `observability/marketplace_agent_event_schema.json` |
| Wire Marketplace agents into enterprise catalog | Implemented in `config/enterprise_ai_agents_catalog.json` |
| Add implementation validation | Implemented in `tests/smoke/test_marketplace_gap_catalog.py` |

## Conclusion

AIOICEngine already covers many operational AI agents, especially ERP/AP, procurement controls, supplier risk, and OIC reliability. The best Marketplace opportunity is to productize the missing layer: Fusion-native generative narratives and controlled agentic workflows that sit directly inside HCM, SCM, ERP, and CX business processes.
