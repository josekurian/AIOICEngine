# PAYROLL_RECONCILIATION_RECIPE

## Purpose
Reconcile payroll results to prior period, costing, GL, payments, and payslip totals

## Package
`AIOIC_HCM_PAYROLL_RECONCILIATION`

## Risk
`HIGH`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `payrollName`
- `payPeriod`
- `comparisonPeriod`

## OIC tools
- `RunHCMExtractTool`
- `GetPayslipSummaryTool`
- `GetPayrollCostingResultsTool`
- `ComparePayrollTotalsTool`
- `SearchPayrollKnowledgeBaseTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_RECONCILIATION_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
