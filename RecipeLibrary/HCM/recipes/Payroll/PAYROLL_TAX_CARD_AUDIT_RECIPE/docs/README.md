# PAYROLL_TAX_CARD_AUDIT_RECIPE

## Purpose
Detect missing or invalid payroll tax calculation cards

## Package
`AIOIC_HCM_PAYROLL_TAX_CARD_AUDIT`

## Risk
`HIGH`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `payrollName`
- `payPeriod`
- `country`

## OIC tools
- `GetPayrollRelationshipTool`
- `GetCalculationCardsTool`
- `SearchPayrollTaxPolicyTool`
- `CreatePayrollExceptionReportTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_TAX_CARD_AUDIT_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
