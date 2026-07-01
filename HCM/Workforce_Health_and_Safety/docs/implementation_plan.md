# Workforce Health and Safety Implementation Plan

## 1. Scope

Workplace incidents, risk assessments, corrective actions, safety compliance, and training tie-ins.

This module is implemented as a set of OIC integrations registered as AI agent tools, plus prompt templates, RAG queries, knowledge graph mappings, and smoke-test payloads. It is called through the shared HCM wrapper endpoint `/agent/hcm/run` with `moduleCode = WORKFORCE_HEALTH_SAFETY`.

## 2. Business goals

- Improve data quality before downstream HCM, payroll, reporting, security, or third-party integrations run.
- Reduce manual triage by letting the module agent select the correct OIC tool and RAG context.
- Standardize exception handling, approval routing, observability, and executive reporting.
- Provide a repeatable test harness for Postman, scripts, schedulers, OCI GenAI Agents, and external agents.

## 3. Primary HCM objects

- Incidents
- Hazards
- Risk Assessments
- Corrective Actions
- Safety Training
- Compliance Reports

## 4. Agent design

- **Safety Incident Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Risk Assessment Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Corrective Action Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Safety Compliance Agent**: module-specific agent with explicit tool whitelist and escalation conditions.

## 5. Use cases

| Use Case Code | Use Case | Risk | Automation Outcome |
|---|---|---|---|
| `WHS_INCIDENT_TRIAGE` | Safety Incident Triage | WRITE_RISK | Classify incidents, recommend next actions, and route severe cases to safety teams. |
| `WHS_CORRECTIVE_ACTION_MONITOR` | Corrective Action Monitor | READ_ONLY | Track overdue corrective actions and escalate unresolved safety risks. |
| `WHS_TRAINING_LINK` | Safety Training Linkage | WRITE_RISK | Recommend or assign safety training based on incident category and policy. |
| `WHS_COMPLIANCE_REPORT` | Safety Compliance Report | READ_ONLY | Generate compliance summary across incidents, actions, and training completion. |

## 6. Integration tool candidates

- `WORKFORCE_HEALTH_SAFETY_GET_METADATA_TOOL`: retrieve HCM object metadata, REST shape, DFF/EFF metadata, and mapping hints.
- `WORKFORCE_HEALTH_SAFETY_VALIDATE_DATA_TOOL`: validate module data against setup, policy, lookup, and approval rules.
- `WORKFORCE_HEALTH_SAFETY_EVENT_PROCESSOR_TOOL`: process HCM Atom feed or business event payloads.
- `WORKFORCE_HEALTH_SAFETY_RAG_SEARCH_TOOL`: retrieve policy, runbook, configuration, and mapping evidence.
- `WORKFORCE_HEALTH_SAFETY_KG_LOOKUP_TOOL`: query relationships across workers, assignments, structures, roles, integrations, reports, and faults.
- `WORKFORCE_HEALTH_SAFETY_EXCEPTION_TOOL`: create exception report, recommended fix, and approval task.
- `WORKFORCE_HEALTH_SAFETY_EXECUTIVE_SUMMARY_TOOL`: summarize risks, volumes, trends, and recommended decisions.

## 7. Prompt templates

- `WHS_INCIDENT_TRIAGE_PROMPT|01.00.0000`
- `WHS_CORRECTIVE_ACTION_MONITOR_PROMPT|01.00.0000`
- `WHS_TRAINING_LINK_PROMPT|01.00.0000`
- `WHS_COMPLIANCE_REPORT_PROMPT|01.00.0000`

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
