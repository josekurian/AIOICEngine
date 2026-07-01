# PAYROLL_PRE_RUN_VALIDATION_RECIPE

## Purpose
Validate payroll readiness before Calculate Payroll

## Package
`AIOIC_HCM_PAYROLL_PRE_RUN_VALIDATION`

## Risk
`MEDIUM`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `payrollName`
- `payPeriod`
- `legislativeDataGroup`

## OIC tools
- `GetPayrollRelationshipsTool`
- `GetCalculationCardsTool`
- `GetElementEntriesTool`
- `GetTimeCardsTool`
- `GetAbsencesTool`
- `SearchPayrollKnowledgeBaseTool`
- `CreatePayrollExceptionTaskTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_PRE_RUN_VALIDATION_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
