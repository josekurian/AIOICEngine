# PAYROLL_RETRO_PAY_ANALYSIS_RECIPE

## Purpose
Analyze retroactive changes and expected retro pay impact

## Package
`AIOIC_HCM_PAYROLL_RETRO_PAY_ANALYSIS`

## Risk
`MEDIUM`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `personNumber`
- `retroStartDate`
- `retroReason`

## OIC tools
- `GetWorkerDetailsTool`
- `GetElementEntriesTool`
- `GetPayrollRelationshipTool`
- `SearchRetroPayPolicyTool`
- `CreateHumanReviewTaskTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_RETRO_PAY_ANALYSIS_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
