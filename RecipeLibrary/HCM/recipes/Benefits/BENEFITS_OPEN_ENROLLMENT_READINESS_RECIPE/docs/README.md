# BENEFITS_OPEN_ENROLLMENT_READINESS_RECIPE

## Purpose
Validate open enrollment setup, eligibility profiles, rates, plans, programs, and communications

## Package
`AIOIC_HCM_BENEFITS_OE_READINESS`

## Risk
`MEDIUM`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `programName`
- `openEnrollmentPeriod`

## OIC tools
- `GetBenefitProgramsTool`
- `GetBenefitPlansTool`
- `GetEligibilityProfilesTool`
- `SearchBenefitsKnowledgeBaseTool`
- `CreateBenefitsExceptionTaskTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe BENEFITS_OPEN_ENROLLMENT_READINESS_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
