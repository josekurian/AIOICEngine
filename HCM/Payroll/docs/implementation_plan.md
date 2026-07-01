# Payroll Implementation Plan

## 1. Scope

Payroll calculation, element entries, balances, calculation cards, payroll flows, payslips, costing, reconciliation, compliance, and audit.

This module is implemented as a set of OIC integrations registered as AI agent tools, plus prompt templates, RAG queries, knowledge graph mappings, and smoke-test payloads. It is called through the shared HCM wrapper endpoint `/agent/hcm/run` with `moduleCode = PAYROLL`.

## 2. Business goals

- Improve data quality before downstream HCM, payroll, reporting, security, or third-party integrations run.
- Reduce manual triage by letting the module agent select the correct OIC tool and RAG context.
- Standardize exception handling, approval routing, observability, and executive reporting.
- Provide a repeatable test harness for Postman, scripts, schedulers, OCI GenAI Agents, and external agents.

## 3. Primary HCM objects

- Payroll Flows
- Element Entries
- Calculation Cards
- Payroll Relationships
- Balances
- Payslips
- Costing
- Payment Methods

## 4. Agent design

- **Payroll Validation Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Payroll Reconciliation Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Payroll Compliance Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Payroll Audit Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Payroll Exception Agent**: module-specific agent with explicit tool whitelist and escalation conditions.

## 5. Use cases

| Use Case Code | Use Case | Risk | Automation Outcome |
|---|---|---|---|
| `PAYROLL_PRE_RUN_AUDIT` | Payroll Pre-run Readiness Audit | READ_ONLY | Check tax cards, payroll relationships, element entries, time cards, absences, and open payroll flows. |
| `PAYROLL_FLOW_SUBMIT` | Submit Payroll Flow with Approval | WRITE_RISK | Submit payroll flows only after validation and human approval gates. |
| `PAYROLL_RECONCILIATION` | Payroll-to-GL Reconciliation | READ_ONLY | Reconcile payroll results, costing, payments, and GL posting extracts. |
| `PAYROLL_VARIANCE_ANALYSIS` | Payroll Variance Analysis | READ_ONLY | Explain earning, deduction, tax, net pay, and department-level variances. |
| `PAYROLL_FAULT_REMEDIATION` | Payroll Integration Fault Remediation | WRITE_RISK | Diagnose failed payroll integrations and suggest or execute safe retries. |

## 6. Integration tool candidates

- `PAYROLL_GET_METADATA_TOOL`: retrieve HCM object metadata, REST shape, DFF/EFF metadata, and mapping hints.
- `PAYROLL_VALIDATE_DATA_TOOL`: validate module data against setup, policy, lookup, and approval rules.
- `PAYROLL_EVENT_PROCESSOR_TOOL`: process HCM Atom feed or business event payloads.
- `PAYROLL_RAG_SEARCH_TOOL`: retrieve policy, runbook, configuration, and mapping evidence.
- `PAYROLL_KG_LOOKUP_TOOL`: query relationships across workers, assignments, structures, roles, integrations, reports, and faults.
- `PAYROLL_EXCEPTION_TOOL`: create exception report, recommended fix, and approval task.
- `PAYROLL_EXECUTIVE_SUMMARY_TOOL`: summarize risks, volumes, trends, and recommended decisions.

## 7. Prompt templates

- `PAYROLL_PRE_RUN_AUDIT_PROMPT|01.00.0000`
- `PAYROLL_FLOW_SUBMIT_PROMPT|01.00.0000`
- `PAYROLL_RECONCILIATION_PROMPT|01.00.0000`
- `PAYROLL_VARIANCE_ANALYSIS_PROMPT|01.00.0000`
- `PAYROLL_FAULT_REMEDIATION_PROMPT|01.00.0000`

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
