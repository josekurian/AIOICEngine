# HCM Master Implementation Plan for AIOICEngine

## 1. Objective

Extend AIOICEngine from payroll-focused automation into a full Oracle Fusion Cloud HCM AI automation platform. The extension organizes each HCM module under `HCM/<module>` and provides module-specific agents, prompt templates, test payloads, RAG queries, knowledge graph mappings, integration wrappers, and implementation plans.

## 2. Principles

1. **Core HR first**: Core HR and Workforce Structures are the foundation for all downstream automation.
2. **One HCM runtime endpoint**: Keep `/agent/hcm/run` stable for Postman, scripts, schedulers, OCI GenAI Agents, external agents, and business apps.
3. **Module-level tool isolation**: Each HCM module owns its tools, payloads, prompts, and tests.
4. **Human approval for sensitive actions**: Security, payroll, benefits, compensation, terminations, role changes, and outbound data changes require explicit approval.
5. **RAG + Knowledge Graph grounding**: Each module has curated policy, configuration, metadata, and known-issue documents indexed for RAG and represented in the knowledge graph.
6. **Observability first**: Every agent action emits trace id, request id, module, use case, risk level, tool calls, and recommended next action.

## 3. Phased implementation roadmap

### Phase 0 — Foundation

- Create `/Users/josekurian/AIOICEngine/HCM` project structure.
- Configure `.env` values for OIC, Fusion HCM, OCI GenAI, RAG/OpenSearch, and mock mode.
- Establish HCM Router Agent and module manifests.
- Establish shared prompt, tool, and test conventions.

### Phase 1 — Core HR + Workforce Structures + Security

- Ingest employees, assignments, legal employers, business units, departments, jobs, positions, roles, and data security metadata.
- Build Core HR and Workforce Structure knowledge graph nodes.
- Build security governance checks for access reviews and role migration.

### Phase 2 — Workforce Lifecycle + Payroll + Absence + Time

- Enable new hire, transfer, promotion, termination, absence impact, time card audit, and payroll readiness automations.
- Configure human approval gates for write-risk transactions.
- Add reconciliation and audit reports.

### Phase 3 — Benefits + Compensation + Talent

- Add benefits enrollment, carrier reconciliation, compensation cycle readiness, performance-to-compensation integration, learning, career, and succession automations.

### Phase 4 — Recruiting + Journeys + HR Help Desk

- Add requisition, candidate, offer, onboarding handoff, journey orchestration, help desk triage, and employee copilot workflows.

### Phase 5 — Reporting, Observability, Release

- Add report/extract cataloging, executive summaries, release workflow, test workflow, model/agent evaluation, and production self-healing operations.

## 4. Single endpoint contract

```json
{
  "requestId": "HCM-REQ-0001",
  "conversationId": "HCM-2026-06",
  "moduleCode": "CORE_HR",
  "useCaseCode": "CORE_HR_EMPLOYEE_360",
  "mode": "ANALYZE_ONLY",
  "businessUnit": "US Operations",
  "legalEmployer": "Vision Corporation",
  "personNumber": "100245",
  "assignmentNumber": "E100245-1",
  "userprompt": "Audit employee 100245 for downstream readiness.",
  "payload": {}
}
```

## 5. Common modes

- `ANALYZE_ONLY`: read-only analysis.
- `SUGGEST_ACTION`: recommend actions but do not update systems.
- `CREATE_DRAFT`: create a draft object or staging file for review.
- `SUBMIT_WITH_APPROVAL`: submit after human approval.
- `AUTO_EXECUTE_LOW_RISK`: only for pre-approved low-risk operations.

## 6. Agent collaboration model

The HCM Router Agent receives every request and dispatches to module agents. Module agents can collaborate through a shared conversation id and knowledge graph context. Example:

```text
Hire event -> Core HR Agent -> Workforce Structures Agent -> Security Agent -> Payroll Agent -> Benefits Agent -> Journeys Agent -> Reporting Agent
```

## 7. Knowledge Graph entities

Core entities include Worker, Person, Assignment, Position, Job, Department, BusinessUnit, LegalEmployer, Role, SecurityProfile, PayrollRelationship, ElementEntry, Absence, TimeCard, BenefitEnrollment, CompensationPlan, Requisition, Candidate, LearningAssignment, Journey, HelpDeskCase, Integration, Fault, Report, Extract, PolicyDocument, and Approval.

## 8. RAG corpus by module

Each module should maintain a curated RAG corpus:

- Configuration workbooks
- Functional design documents
- Technical design documents
- OIC mappings
- Error catalogs
- Runbooks
- Business policies
- Test scripts
- Release notes
- Security matrix

## 9. Production guardrails

- Mask or minimize sensitive employee, payroll, compensation, and health/safety data.
- Require approval for write-risk operations.
- Log all tool calls.
- Deny actions outside the module scope.
- Separate development, test, and production credentials.
- Use service roles with least privilege.
- Use validation prompts that instruct agents to cite source records, tools, and policy snippets.

## 10. Test strategy

Each module includes payloads for happy path, missing data, security exception, downstream failure, RAG retrieval, and human approval. The top-level smoke test executes all module payloads against the local mock server or real OIC wrapper endpoint.
