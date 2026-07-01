# Talent Review Implementation Plan

## 1. Scope

Talent pools, succession planning, potential ratings, calibration, readiness, and retention risk signals.

This module is implemented as a set of OIC integrations registered as AI agent tools, plus prompt templates, RAG queries, knowledge graph mappings, and smoke-test payloads. It is called through the shared HCM wrapper endpoint `/agent/hcm/run` with `moduleCode = TALENT_REVIEW`.

## 2. Business goals

- Improve data quality before downstream HCM, payroll, reporting, security, or third-party integrations run.
- Reduce manual triage by letting the module agent select the correct OIC tool and RAG context.
- Standardize exception handling, approval routing, observability, and executive reporting.
- Provide a repeatable test harness for Postman, scripts, schedulers, OCI GenAI Agents, and external agents.

## 3. Primary HCM objects

- Talent Reviews
- Talent Pools
- Succession Plans
- Potential Ratings
- Risk of Loss
- Readiness

## 4. Agent design

- **Talent Review Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Succession Planning Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Skills Signal Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Retention Risk Agent**: module-specific agent with explicit tool whitelist and escalation conditions.

## 5. Use cases

| Use Case Code | Use Case | Risk | Automation Outcome |
|---|---|---|---|
| `TALENT_REVIEW_PREP` | Talent Review Prep Assistant | READ_ONLY | Prepare talent review packs using performance, skills, career, and learning signals. |
| `TALENT_SUCCESSION_GAP` | Succession Gap Analysis | READ_ONLY | Find critical roles without successors and recommend actions based on skills and readiness. |
| `TALENT_POOL_SYNC` | Talent Pool Synchronization | WRITE_RISK | Synchronize curated talent pools to learning campaigns and leadership programs. |
| `TALENT_RETENTION_INSIGHTS` | Retention Insight Summary | READ_ONLY | Summarize retention risk indicators and route sensitive recommendations to HR leaders. |

## 6. Integration tool candidates

- `TALENT_REVIEW_GET_METADATA_TOOL`: retrieve HCM object metadata, REST shape, DFF/EFF metadata, and mapping hints.
- `TALENT_REVIEW_VALIDATE_DATA_TOOL`: validate module data against setup, policy, lookup, and approval rules.
- `TALENT_REVIEW_EVENT_PROCESSOR_TOOL`: process HCM Atom feed or business event payloads.
- `TALENT_REVIEW_RAG_SEARCH_TOOL`: retrieve policy, runbook, configuration, and mapping evidence.
- `TALENT_REVIEW_KG_LOOKUP_TOOL`: query relationships across workers, assignments, structures, roles, integrations, reports, and faults.
- `TALENT_REVIEW_EXCEPTION_TOOL`: create exception report, recommended fix, and approval task.
- `TALENT_REVIEW_EXECUTIVE_SUMMARY_TOOL`: summarize risks, volumes, trends, and recommended decisions.

## 7. Prompt templates

- `TALENT_REVIEW_PREP_PROMPT|01.00.0000`
- `TALENT_SUCCESSION_GAP_PROMPT|01.00.0000`
- `TALENT_POOL_SYNC_PROMPT|01.00.0000`
- `TALENT_RETENTION_INSIGHTS_PROMPT|01.00.0000`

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
