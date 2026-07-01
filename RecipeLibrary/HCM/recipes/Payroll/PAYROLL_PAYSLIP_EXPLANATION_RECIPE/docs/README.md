# PAYROLL_PAYSLIP_EXPLANATION_RECIPE

## Purpose
Explain payslip changes to HR service desk with masked sensitive information

## Package
`AIOIC_HCM_PAYROLL_PAYSLIP_EXPLANATION`

## Risk
`MEDIUM`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `personNumber`
- `currentPayPeriod`
- `compareToPayPeriod`

## OIC tools
- `GetPayslipSummaryTool`
- `GetElementEntriesTool`
- `ComparePayslipsTool`
- `SearchPayrollKnowledgeBaseTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_PAYSLIP_EXPLANATION_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
