# Career Development Implementation Plan

## 1. Scope

Career paths, development goals, skills, gigs, mentoring, opportunity marketplace, and learning recommendations.

This module is implemented as a set of OIC integrations registered as AI agent tools, plus prompt templates, RAG queries, knowledge graph mappings, and smoke-test payloads. It is called through the shared HCM wrapper endpoint `/agent/hcm/run` with `moduleCode = CAREER_DEVELOPMENT`.

## 2. Business goals

- Improve data quality before downstream HCM, payroll, reporting, security, or third-party integrations run.
- Reduce manual triage by letting the module agent select the correct OIC tool and RAG context.
- Standardize exception handling, approval routing, observability, and executive reporting.
- Provide a repeatable test harness for Postman, scripts, schedulers, OCI GenAI Agents, and external agents.

## 3. Primary HCM objects

- Career Paths
- Development Goals
- Skills
- Mentoring
- Gigs
- Opportunities
- Learning Recommendations

## 4. Agent design

- **Career Path Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Skills Gap Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Learning Recommendation Agent**: module-specific agent with explicit tool whitelist and escalation conditions.
- **Opportunity Marketplace Agent**: module-specific agent with explicit tool whitelist and escalation conditions.

## 5. Use cases

| Use Case Code | Use Case | Risk | Automation Outcome |
|---|---|---|---|
| `CAREER_SKILLS_GAP` | Skills Gap Analysis | READ_ONLY | Compare target roles to worker skills and recommend learning/development steps. |
| `CAREER_LEARNING_SYNC` | Career-to-Learning Sync | WRITE_RISK | Create learning recommendations from career goals and skills gaps. |
| `CAREER_OPPORTUNITY_MATCH` | Opportunity Match Assistant | READ_ONLY | Match employees to gigs, mentors, roles, and development journeys. |
| `CAREER_PATH_RAG_QA` | Career Policy RAG Assistant | READ_ONLY | Answer employee career policy questions using curated HR knowledge. |

## 6. Integration tool candidates

- `CAREER_DEVELOPMENT_GET_METADATA_TOOL`: retrieve HCM object metadata, REST shape, DFF/EFF metadata, and mapping hints.
- `CAREER_DEVELOPMENT_VALIDATE_DATA_TOOL`: validate module data against setup, policy, lookup, and approval rules.
- `CAREER_DEVELOPMENT_EVENT_PROCESSOR_TOOL`: process HCM Atom feed or business event payloads.
- `CAREER_DEVELOPMENT_RAG_SEARCH_TOOL`: retrieve policy, runbook, configuration, and mapping evidence.
- `CAREER_DEVELOPMENT_KG_LOOKUP_TOOL`: query relationships across workers, assignments, structures, roles, integrations, reports, and faults.
- `CAREER_DEVELOPMENT_EXCEPTION_TOOL`: create exception report, recommended fix, and approval task.
- `CAREER_DEVELOPMENT_EXECUTIVE_SUMMARY_TOOL`: summarize risks, volumes, trends, and recommended decisions.

## 7. Prompt templates

- `CAREER_SKILLS_GAP_PROMPT|01.00.0000`
- `CAREER_LEARNING_SYNC_PROMPT|01.00.0000`
- `CAREER_OPPORTUNITY_MATCH_PROMPT|01.00.0000`
- `CAREER_PATH_RAG_QA_PROMPT|01.00.0000`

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
