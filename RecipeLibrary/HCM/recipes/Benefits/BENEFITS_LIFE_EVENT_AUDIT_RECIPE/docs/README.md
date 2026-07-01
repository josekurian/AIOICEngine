# BENEFITS_LIFE_EVENT_AUDIT_RECIPE

## Purpose
Validate life events such as marriage, birth, divorce, and loss of coverage

## Package
`AIOIC_HCM_BENEFITS_LIFE_EVENT_AUDIT`

## Risk
`HIGH`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `personNumber`
- `lifeEventType`
- `eventDate`

## OIC tools
- `GetLifeEventsTool`
- `GetBenefitsEnrollmentsTool`
- `ValidateLifeEventDocumentsTool`
- `SearchBenefitsComplianceTool`
- `CreateHumanReviewTaskTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe BENEFITS_LIFE_EVENT_AUDIT_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
