# PAYROLL_EXECUTIVE_CONTROL_RECIPE

## Purpose
Generate daily payroll control dashboard and executive summary

## Package
`AIOIC_HCM_PAYROLL_EXEC_CONTROL`

## Risk
`LOW`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `runDate`
- `payrollName`

## OIC tools
- `MonitorPayrollFlowTool`
- `RunPayrollControlExtractTool`
- `SearchPayrollRunbookTool`
- `GenerateExecutiveSummaryTool`
- `SendPayrollNotificationTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_EXECUTIVE_CONTROL_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
