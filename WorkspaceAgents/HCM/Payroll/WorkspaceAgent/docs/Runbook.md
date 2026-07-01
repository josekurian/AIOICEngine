# Operations Runbook

## Daily monitoring

- Monitor extract runs and delivery failures.
- Monitor formula execution error trends.
- Review high-risk remediation recommendations pending approval.
- Generate executive summary for payroll operations.

## Incident workflow

1. Receive formula or extract failure.
2. Run `TROUBLESHOOT_EXTRACT_FAILURE` or `DIAGNOSE_FORMULA_ERROR`.
3. Review RAG evidence and root cause classification.
4. Generate remediation draft.
5. Route to approval if any artifact or Fusion configuration will change.
6. Re-test in DEV/TEST.
7. Release after audit pass.
