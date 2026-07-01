# PAYROLL_FLOW_MONITORING_RECIPE

## Purpose
Monitor payroll flow status, checklist failures, and corrective actions

## Package
`AIOIC_HCM_PAYROLL_FLOW_MONITORING`

## Risk
`LOW`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `flowInstanceName`
- `flowInstanceId`

## OIC tools
- `MonitorPayrollFlowTool`
- `GetPayrollFlowChecklistTool`
- `SearchPayrollErrorCatalogTool`
- `CreatePayrollExceptionReportTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_FLOW_MONITORING_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
