# BENEFITS_CARRIER_RECONCILIATION_RECIPE

## Purpose
Reconcile HCM benefits enrollments with carrier files

## Package
`AIOIC_HCM_BENEFITS_CARRIER_RECON`

## Risk
`HIGH`

## Default mode
`ANALYZE_ONLY`

## Required payload fields
- `carrierName`
- `fileName`
- `planYear`

## OIC tools
- `GetBenefitsEnrollmentsTool`
- `ReadCarrierFileTool`
- `CompareCarrierEnrollmentTool`
- `SearchBenefitsKnowledgeBaseTool`
- `CreateBenefitsExceptionTaskTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe BENEFITS_CARRIER_RECONCILIATION_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
