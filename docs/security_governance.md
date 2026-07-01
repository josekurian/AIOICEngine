# Security and Governance Model

## Guardrail principles

- Payroll write actions require approval by default.
- Security migration and connection credential changes require approval.
- Autonomous recovery is limited to low-risk, pre-approved remediation patterns.
- All agent decisions must include evidence, tool calls, and confidence.
- Sensitive payloads must be masked in logs.

## Risk categories

| Risk | Examples | Default behavior |
|---|---|---|
| Read-only | status checks, RAG search, summaries | allow |
| Draft | draft mapping, draft element entry, draft config migration | allow with review |
| Write-risk | create element entry, submit payroll flow, retry failed integration | approval required |
| Critical | security migration, bank/payment files, production payroll updates | dual approval required |

## Agent governance checks

- Did the agent use the correct tool?
- Did the agent cite policy or runbook evidence?
- Was the payload schema valid?
- Were write actions blocked unless approved?
- Were PII and payroll-sensitive fields masked?
- Did the final answer include clear next actions?
