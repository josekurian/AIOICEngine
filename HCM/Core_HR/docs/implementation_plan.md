# Core HR (Global Human Resources) Implementation Plan

## 1. Scope

Master employee/person, employment, assignment, work relationship, contact, and lifecycle records used by every downstream HCM module.

This module is implemented as a set of OIC integrations registered as AI agent tools, plus prompt templates, RAG queries, knowledge graph mappings, and smoke-test payloads. It is called through the shared HCM wrapper endpoint `/agent/hcm/run` with `moduleCode = CORE_HR`.

## 2. Business goals

- Improve data quality before downstream HCM, payroll, reporting, security, or third-party integrations run.
- Reduce manual triage by letting the module agent select the correct OIC tool and RAG context.
- Standardize exception handling, approval routing, observability, and executive reporting.
- Provide a repeatable test harness for Postman, scripts, schedulers, OCI GenAI Agents, and external agents.

## 3. Primary HCM objects

- Workers
- Persons
- Assignments
- Work Relationships
- Contacts
- Documents of Record
- Person Legislative Info

## 4. Agent design

- **CoreHR Data Quality Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Employee Lifecycle Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Person Data Compliance Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **HCM Event Router Agent**: module-specific agent with explicit tool whitelist and escalation conditions.

## 5. Use cases

| Use Case Code | Use Case | Risk | Automation Outcome |
|---|---|---|---|
| `CORE_HR_EMPLOYEE_360` | Employee 360 Data Quality Audit | READ_ONLY | Audit worker, assignment, contact, document, and legislative data before downstream integration. |
| `CORE_HR_NEW_HIRE_SYNC` | New Hire Integration Orchestration | WRITE_RISK | Detect new-hire Atom events and synchronize validated employee data to payroll, IAM, service desk, and downstream apps. |
| `CORE_HR_TERMINATION_EVENT` | Termination Event Automation | WRITE_RISK | Validate termination dates, active assignments, pending actions, access removal, and downstream notifications. |
| `CORE_HR_DFF_EFF_MAPPING` | DFF/EFF Mapping Recommendation | READ_ONLY | Discover descriptive and extensible flexfields and recommend OIC mappings for downstream integrations. |

## 6. Integration tool candidates

- `CORE_HR_GET_METADATA_TOOL`: retrieve HCM object metadata, REST shape, DFF/EFF metadata, and mapping hints.
- `CORE_HR_VALIDATE_DATA_TOOL`: validate module data against setup, policy, lookup, and approval rules.
- `CORE_HR_EVENT_PROCESSOR_TOOL`: process HCM Atom feed or business event payloads.
- `CORE_HR_RAG_SEARCH_TOOL`: retrieve policy, runbook, configuration, and mapping evidence.
- `CORE_HR_KG_LOOKUP_TOOL`: query relationships across workers, assignments, structures, roles, integrations, reports, and faults.
- `CORE_HR_EXCEPTION_TOOL`: create exception report, recommended fix, and approval task.
- `CORE_HR_EXECUTIVE_SUMMARY_TOOL`: summarize risks, volumes, trends, and recommended decisions.

## 7. Prompt templates

- `CORE_HR_EMPLOYEE_360_PROMPT|01.00.0000`
- `CORE_HR_NEW_HIRE_SYNC_PROMPT|01.00.0000`
- `CORE_HR_TERMINATION_EVENT_PROMPT|01.00.0000`
- `CORE_HR_DFF_EFF_MAPPING_PROMPT|01.00.0000`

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
