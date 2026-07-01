# PAYROLL_COSTING_EXCEPTION_RECIPE

## Purpose
Analyze payroll costing failures and missing cost-center/project values

## Package
`AIOIC_HCM_PAYROLL_COSTING_EXCEPTION`

## Risk
`MEDIUM`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `flowInstanceId`
- `payPeriod`

## OIC tools
- `MonitorPayrollFlowTool`
- `GetPayrollCostingErrorsTool`
- `GetCostCenterMappingTool`
- `SearchCostingRunbookTool`
- `CreatePayrollExceptionReportTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_COSTING_EXCEPTION_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
