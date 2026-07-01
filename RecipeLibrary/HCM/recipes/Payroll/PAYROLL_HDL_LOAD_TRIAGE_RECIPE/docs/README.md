# PAYROLL_HDL_LOAD_TRIAGE_RECIPE

## Purpose
Validate HDL payloads, submit data load, monitor status, and classify errors

## Package
`AIOIC_HCM_PAYROLL_HDL_LOAD_TRIAGE`

## Risk
`HIGH`

## Default mode
`SUBMIT_WITH_APPROVAL`

## Required payload fields
- `fileName`
- `loadType`

## OIC tools
- `ValidateHDLFileTool`
- `LoadHDLFileTool`
- `MonitorHDLDataSetTool`
- `ClassifyHDLErrorTool`
- `CreatePayrollExceptionReportTool`

## Test

```bash
./HCMRecipeAutomation.sh run-recipe PAYROLL_HDL_LOAD_TRIAGE_RECIPE
```

## Production notes

- Keep writes behind human approval.
- Use RAG for policy and runbook decisions.
- Store audit trail for agent decision, tool selection, and response payload.
- Use OpenAI sidecar only for advisory classification, summarization, and evaluation.
