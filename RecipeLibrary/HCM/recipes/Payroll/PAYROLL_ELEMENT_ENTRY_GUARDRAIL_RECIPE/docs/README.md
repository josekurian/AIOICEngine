# PAYROLL_ELEMENT_ENTRY_GUARDRAIL_RECIPE

## Purpose
Review bonus, allowance, deduction, garnishment, and adjustment entries before processing

## Package
`AIOIC_HCM_PAYROLL_ELEMENT_GUARDRAIL`

## Risk
`HIGH`

## Default mode
`SUBMIT_WITH_APPROVAL`

## Required payload fields
- `personNumber`
- `elementName`
- `amount`
- `effectiveDate`

## OIC tools
- `GetWorkerDetailsTool`
- `GetElementEntriesTool`
- `ValidateElementEligibilityTool`
- `SearchPayrollPolicyTool`
- `CreateHumanReviewTaskTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_ELEMENT_ENTRY_GUARDRAIL_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
