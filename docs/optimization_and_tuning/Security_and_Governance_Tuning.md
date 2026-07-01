# Security and Governance Tuning

## Scope

Security and governance tuning applies to agent permissions, tool permissions, data access, SoD, audit, approvals, prompt safety, logs, secrets, and environment controls.

## Required tuning areas

- Least-privilege tool access.
- Environment access separation.
- Human approval for write-risk actions.
- Sensitive data handling.
- Audit evidence.
- Segregation of duties.
- Policy drift detection.
- Incident escalation.

## Tuning checklist

1. Classify every workflow step as read-only, analyze-only, approval-required, or write-risk.
2. Require approval for payroll, financial, security, mass update, and external notification actions.
3. Mask secrets and sensitive personal data in prompts, logs, traces, and reports.
4. Map agents and assistants to roles, permissions, and SoD constraints.
5. Add governance review before enabling autonomous remediation.
6. Retain audit evidence for decisions, approvals, tool calls, and rollback actions.
7. Review access and policy drift on a scheduled basis.

