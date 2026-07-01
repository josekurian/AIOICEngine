# BENEFITS_EMPLOYEE_COPILOT_RECIPE

## Purpose
Answer employee benefits questions using plan documents and enrollment data

## Package
`AIOIC_HCM_BENEFITS_EMPLOYEE_COPILOT`

## Risk
`MEDIUM`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `personNumber`
- `question`

## OIC tools
- `GetBenefitsEnrollmentsTool`
- `SearchBenefitsPlanDocumentsTool`
- `MaskSensitiveDataTool`
- `CreateHRHelpDeskCaseTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe BENEFITS_EMPLOYEE_COPILOT_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
