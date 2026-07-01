# Sub-Agent and AI Assistant Optimization

## Requirement

Every major AI Agent must declare required Sub-Agents and user-facing or operator-facing AI assistants. Sub-Agents handle specialized internal work. AI assistants provide guided interaction for business users, operators, approvers, developers, testers, and auditors.

## Required Sub-Agent patterns

- Retrieval Sub-Agent for RAG, policy lookup, runbook lookup, and knowledge graph context.
- Validation Sub-Agent for schema checks, data quality checks, security checks, and completeness checks.
- Tool Execution Sub-Agent for governed OIC, Fusion API, file, and reporting actions.
- Approval Sub-Agent for routing, evidence preparation, and decision capture.
- Test Sub-Agent for unit, smoke, regression, and evaluation case execution.
- Observability Sub-Agent for trace review, metric correlation, and incident evidence.
- Release Sub-Agent for package migration, configuration comparison, and rollback planning.
- Cost Sub-Agent for token, model, tool, retrieval, and infrastructure usage review.

## Required AI assistant patterns

- Business Process Assistant for guided transaction and process support.
- Operations Assistant for monitoring, triage, and remediation.
- Developer Assistant for integration, prompt, API, and workflow implementation.
- Tester Assistant for test planning, test execution, and defect capture.
- Security Assistant for access, SoD, audit, and policy review.
- Release Assistant for migration planning and deployment readiness.
- Executive Assistant for summaries, KPIs, risk highlights, and action tracking.

## Tuning checklist

1. Add Sub-Agents when a task requires specialized context, tools, approvals, or risk controls.
2. Add AI assistants when users need repeatable guided interaction.
3. Keep Sub-Agent outputs structured and auditable.
4. Keep assistant outputs clear, role-specific, and action-oriented.
5. Evaluate handoff quality between primary agents, Sub-Agents, assistants, and humans.

