# HR Help Desk Implementation Plan

## 1. Scope

HR service requests, case management, knowledge articles, SLA monitoring, triage, routing, and employee support analytics.

This module is implemented as a set of OIC integrations registered as AI agent tools, plus prompt templates, RAG queries, knowledge graph mappings, and smoke-test payloads. It is called through the shared HCM wrapper endpoint `/agent/hcm/run` with `moduleCode = HR_HELP_DESK`.

## 2. Business goals

- Improve data quality before downstream HCM, payroll, reporting, security, or third-party integrations run.
- Reduce manual triage by letting the module agent select the correct OIC tool and RAG context.
- Standardize exception handling, approval routing, observability, and executive reporting.
- Provide a repeatable test harness for Postman, scripts, schedulers, OCI GenAI Agents, and external agents.

## 3. Primary HCM objects

- Service Requests
- Cases
- Knowledge Articles
- SLAs
- Categories
- Routing Rules

## 4. Agent design

- **HR Case Triage Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Knowledge Retrieval Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **SLA Monitor Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Case Resolution Agent**: module-specific agent with explicit tool whitelist and escalation conditions.

## 5. Use cases

| Use Case Code | Use Case | Risk | Automation Outcome |
|---|---|---|---|
| `HD_CASE_TRIAGE` | HR Case Triage | WRITE_RISK | Classify HR help desk cases, suggest category, severity, ownership, and next actions. |
| `HD_KNOWLEDGE_ANSWER` | Knowledge Article Answering | READ_ONLY | Use RAG over HR policies and help desk articles to draft answers. |
| `HD_SLA_ESCALATION` | SLA Escalation Monitor | WRITE_RISK | Monitor breached or at-risk HR service requests and escalate appropriately. |
| `HD_CASE_ROOT_CAUSE` | Case Root Cause Analytics | READ_ONLY | Group cases by root cause and recommend automation opportunities. |

## 6. Integration tool candidates

- `HR_HELP_DESK_GET_METADATA_TOOL`: retrieve HCM object metadata, REST shape, DFF/EFF metadata, and mapping hints.
- `HR_HELP_DESK_VALIDATE_DATA_TOOL`: validate module data against setup, policy, lookup, and approval rules.
- `HR_HELP_DESK_EVENT_PROCESSOR_TOOL`: process HCM Atom feed or business event payloads.
- `HR_HELP_DESK_RAG_SEARCH_TOOL`: retrieve policy, runbook, configuration, and mapping evidence.
- `HR_HELP_DESK_KG_LOOKUP_TOOL`: query relationships across workers, assignments, structures, roles, integrations, reports, and faults.
- `HR_HELP_DESK_EXCEPTION_TOOL`: create exception report, recommended fix, and approval task.
- `HR_HELP_DESK_EXECUTIVE_SUMMARY_TOOL`: summarize risks, volumes, trends, and recommended decisions.

## 7. Prompt templates

- `HD_CASE_TRIAGE_PROMPT|01.00.0000`
- `HD_KNOWLEDGE_ANSWER_PROMPT|01.00.0000`
- `HD_SLA_ESCALATION_PROMPT|01.00.0000`
- `HD_CASE_ROOT_CAUSE_PROMPT|01.00.0000`

Prompt templates must include: role, goal, allowed tools, denied tools, human approval conditions, expected JSON response, and evidence requirements.

## 8. RAG plan

Index these document types for this module:

- Functional and technical design documents
- Configuration workbooks
- Business policies and SOPs
- Integration mappings and lookup definitions
- Error catalogs and runbooks
- Test scripts and expected outputs
- Release notes and known issues

Use hybrid search when exact configuration terms matter, and semantic search when the user asks by meaning.

## 9. Knowledge graph plan

Create module-specific nodes for the primary HCM objects and connect them to:

- Worker / Assignment
- Department / Business Unit / Legal Employer
- Role / Security Profile
- Integration / OIC Package / OIC Lookup / Mapping
- Policy Document / RAG Chunk
- Fault / Root Cause / Recommended Fix
- Approval / Human Owner

## 10. Security and approval gates

- Read-only analysis can run in `ANALYZE_ONLY` mode.
- Any update, submit, synchronization, outbound file, or security change must use `SUBMIT_WITH_APPROVAL` or `CREATE_DRAFT` first.
- Mask sensitive fields in responses unless explicitly needed by the authorized operator.
- Log request id, user, module, use case, tools called, evidence, and decision.

## 11. Testing workflow

- Run local mock tests with `EXECUTION_MODE=MOCK`.
- Run OIC dry-run tests with `EXECUTION_MODE=DRY_RUN`.
- Run real OIC tests only in a non-production environment first.
- Keep write-risk tests disabled unless `RUN_WRITE_RISK_TESTS=true`.

## 12. Production readiness checklist

- OIC connections tested.
- HCM roles and privileges validated.
- Agent tools registered and scoped.
- Prompt templates reviewed.
- RAG corpus approved by module owner.
- Knowledge graph ingestion completed.
- Human approval workflow tested.
- Observability dashboards configured.
- Runbooks published.
