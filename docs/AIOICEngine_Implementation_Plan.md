# AIOICEngine Implementation Plan

## 1. Purpose

AIOICEngine is an AI-assisted Oracle Integration Cloud automation framework for Fusion Apps, Oracle Payroll, integration delivery, operational monitoring, and self-healing remediation.

The implementation uses one stable external endpoint that can be called by Postman, scripts, schedulers, business applications, OCI Generative AI Agents, external agent frameworks, or MCP clients:

```http
POST /agent/aioic/run
```

The endpoint invokes an OIC AI Agent action. The agent selects the correct OIC integrations as tools based on `capabilityCode`, `userprompt`, context, RAG results, policy guardrails, and approval requirements.

## 2. Reference architecture

```text
Fusion Apps
     |
     v
+-------------------+
| OIC Integrations  |
+-------------------+
     |
     v
+-----------------------------+
| OIC AI Automation Engine    |
| - Mapping Agent             |
| - Validation Agent          |
| - Reconciliation Agent      |
| - Compliance Agent          |
| - Monitoring Agent          |
| - Exception Agent           |
| - Audit Agent               |
| - Executive Copilot Agent   |
+-----------------------------+
     |
     v
+-----------------------------+
| Knowledge Graph + RAG       |
+-----------------------------+
```

## 3. Main components

### 3.1 OIC REST wrapper integration

The REST wrapper is the external entry point for all agents and clients. It normalizes requests, enforces security, logs correlation ids, invokes the AI Agent action, and returns a consistent response schema.

### 3.2 OIC AI Automation Engine

The AI Automation Engine is implemented as one or more OIC AI Agents with registered OIC integrations as agentic tools:

- Mapping Agent
- Validation Agent
- Reconciliation Agent
- Compliance Agent
- Monitoring Agent
- Exception Agent
- Audit Agent
- Executive Copilot Agent
- Migration Agent
- Release Agent
- Testing Agent
- Governance Agent

### 3.3 Knowledge Graph + RAG

The knowledge layer stores and retrieves operational context:

- OIC integrations, connections, lookups, schedules, packages, versions, and dependencies
- Fusion Apps metadata, payroll definitions, flow patterns, HCM extracts, HDL templates
- Fault history, remediation patterns, incident tickets, root causes, run books
- Payroll policies, audit rules, compliance checklists, mapping standards
- Test results, agent evaluation results, release notes, approvals, and governance records

The knowledge layer supports both semantic retrieval and graph traversal. RAG answers “what policy/runbook/previous fix applies?” while the graph answers “what objects are connected and what is impacted?”

## 4. Common request schema

```json
{
  "requestId": "AIOIC-REQ-2026-0001",
  "conversationId": "AIOIC-CONV-2026-0001",
  "capabilityCode": "PAYROLL_VALIDATION",
  "mode": "ANALYZE_ONLY",
  "sourceSystem": "Fusion HCM",
  "targetSystem": "Oracle ERP",
  "businessObject": "Payroll",
  "userprompt": "Validate payroll readiness and identify blockers.",
  "payload": {}
}
```

Recommended `mode` values:

- `ANALYZE_ONLY`
- `SUGGEST_ACTION`
- `CREATE_DRAFT`
- `SUBMIT_WITH_APPROVAL`
- `AUTO_EXECUTE_LOW_RISK`

## 5. Sequence diagram: Payroll AI Automation

```mermaid
sequenceDiagram
    participant Event as Payroll Event
    participant OIC as OIC Scheduled Integration
    participant Validation as Validation Agent
    participant Recon as Reconciliation Agent
    participant Compliance as Compliance Agent
    participant Audit as Audit Agent
    participant ERP as ERP Posting
    participant Monitoring as Monitoring Agent
    participant Exec as Executive Summary

    Event->>OIC: Payroll cycle trigger
    OIC->>Validation: Validate setup, cards, time, absences
    Validation-->>OIC: Blockers and warnings
    OIC->>Recon: Compare payroll results vs prior period / source data
    Recon-->>OIC: Variance summary
    OIC->>Compliance: Check policy and jurisdiction rules
    Compliance-->>OIC: Compliance findings
    OIC->>Audit: Generate audit evidence
    Audit-->>OIC: Audit trail and control results
    OIC->>ERP: Post approved payroll accounting entries
    ERP-->>OIC: Posting status
    OIC->>Monitoring: Track flow and posting status
    Monitoring-->>OIC: Completion state
    OIC->>Exec: Generate executive summary
```

## 6. Sequence diagram: OIC Fault Remediation

```mermaid
sequenceDiagram
    participant Failure as Integration Failure
    participant Monitoring as Monitoring Agent
    participant Exception as Exception Agent
    participant KG as Knowledge Graph Search
    participant Fix as Recommended Fix
    participant Auto as Auto Remediation
    participant Human as Human Approval
    participant Reprocess as Reprocess Integration

    Failure->>Monitoring: Fault emitted
    Monitoring->>Exception: Classify fault and extract context
    Exception->>KG: Search similar faults, mappings, connections, runbooks
    KG-->>Exception: Related root causes and fixes
    Exception->>Fix: Generate recommended fix
    alt Low-risk known issue
        Fix->>Auto: Apply approved remediation pattern
        Auto->>Reprocess: Retry/reprocess integration
    else High-risk or uncertain
        Fix->>Human: Request approval with evidence
        Human->>Reprocess: Approve and reprocess
    end
```

## 7. Implementation phases

### Phase 0 — Foundation and guardrails

- Create `/Users/josekurian/AIOICEngine` project structure.
- Configure `.env` and secrets management.
- Create OIC project and base REST wrapper integration.
- Set default execution mode to `DRY_RUN`.
- Define governance policy: all payroll write actions require approval.

### Phase 1 — Discovery and metadata ingestion

- Discover OIC integrations, connections, lookups, schedules, projects, packages, and versions.
- Discover Fusion Apps metadata needed for payroll and ERP posting.
- Ingest metadata into JSONL, object storage, graph store, and vector index.
- Build dependency graph: integration → connection → lookup → endpoint → business object.

### Phase 2 — Knowledge Graph + RAG

- Create graph schema for systems, integrations, mappings, faults, tools, agents, policies, and approvals.
- Ingest runbooks, payroll SOPs, integration standards, mapping guides, and exception history.
- Configure semantic, text, and hybrid search.
- Add RAG evaluation test sets.

### Phase 3 — Agent and tool buildout

- Build Mapping, Validation, Reconciliation, Compliance, Monitoring, Exception, Audit, Migration, Testing, Release, and Executive Copilot agents.
- Register active OIC integrations as tools.
- Define prompt templates for all high-value capabilities.
- Add agent collaboration routing rules.

### Phase 4 — Payroll automation experiments

- Run read-only payroll validation and readiness checks.
- Run payroll reconciliation and variance checks.
- Run payroll compliance and audit summaries.
- Test human-in-the-loop approval workflows.
- Enable low-risk auto-execution only after evaluation.

### Phase 5 — OIC operations and self-healing

- Detect integration faults.
- Classify known fault signatures.
- Retrieve similar historical resolutions.
- Suggest or apply remediation.
- Retry/reprocess integration instances based on policy.

### Phase 6 — Migration, release, and testing automation

- Automate export/import of OIC packages.
- Migrate lookups, configuration, and security assignments.
- Run automated test suites after migration.
- Generate release notes, control reports, and go/no-go recommendation.

### Phase 7 — Observability, evaluation, and governance

- Instrument each request with correlation id, tool calls, latency, and decision evidence.
- Score agent responses against expected outputs.
- Track hallucination risk, unsafe tool usage, failed approvals, and reprocess outcomes.
- Review agent governance dashboard monthly.

## 8. Capability catalog

See `config/capabilities.yaml` for the machine-readable catalog. The initial 30 capabilities are:

1. Discovery Workflow
2. Metadata Ingestion
3. Knowledge Graph Population
4. Agent Collaboration
5. Payroll Validation
6. Payroll Reconciliation
7. Payroll Compliance
8. Payroll Audit
9. OIC Mapping Generation
10. OIC Fault Remediation
11. OIC Lookup Optimization
12. Event Processing
13. Scheduled Integration Execution
14. Integration Retry
15. Autonomous Recovery
16. Data Migration Execution
17. Configuration Migration
18. Security Migration
19. Testing Workflow
20. Release Workflow
21. Agent Evaluation
22. Agent Governance
23. AI Escalation
24. Human-in-the-loop Approval
25. Executive Copilot Workflow
26. Knowledge Retrieval
27. RAG Query
28. Observability Workflow
29. Root Cause Analysis
30. Self-Healing Operations

## 9. Minimum viable experiment

1. Start local mock server.
2. Run smoke tests for all 30 capabilities.
3. Import wrapper integration into OIC.
4. Activate wrapper integration.
5. Register read-only OIC tools.
6. Create prompt templates.
7. Run Postman collection against OIC.
8. Enable scheduler for daily payroll control report.
9. Add read-only fault remediation recommendations.
10. Add human approval for all write-risk actions.

## 10. Production hardening checklist

- Use OAuth client credentials or approved enterprise auth for REST invocations.
- Do not store secrets in `.env` for production; use OCI Vault or an enterprise secret manager.
- Require approval for payroll write actions and security changes.
- Require deterministic validation checks before agent-generated updates.
- Log every prompt, payload hash, tool call, approval, and output summary.
- Mask PII and payroll-sensitive values in logs and reports.
- Maintain regression tests for each prompt template.
- Maintain rollback plans for packages, lookups, mappings, and migrated configuration.
- Version every integration, prompt template, RAG corpus, and agent policy.
