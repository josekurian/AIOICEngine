# BENEFITS_DEDUCTION_PAYROLL_SYNC_RECIPE

## Purpose
Ensure benefits deductions flow correctly to payroll element entries

## Package
`AIOIC_HCM_BENEFITS_PAYROLL_SYNC`

## Risk
`HIGH`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `payrollName`
- `payPeriod`
- `benefitProgram`

## OIC tools
- `GetBenefitsEnrollmentsTool`
- `GetElementEntriesTool`
- `CompareDeductionSetupTool`
- `SearchPayrollBenefitsPolicyTool`
- `CreateExceptionTaskTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe BENEFITS_DEDUCTION_PAYROLL_SYNC_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
