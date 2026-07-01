# AIOICEngine HCM Recipe Library

This directory contains a single-script automation framework for **10 Oracle HCM Payroll OIC AI recipes** and **5 Oracle HCM Benefits OIC AI recipes**.

Target local path:

```bash
/Users/josekurian/AIOICEngine/RecipeLibrary/HCM
```

The main automation entry point is:

```bash
./HCMRecipeAutomation.sh <command>
```

## What this library supports

- Recipe catalog management
- Local recipe scaffolding
- OIC package import and activation hooks
- OIC AI Agent prompt template payload generation
- OpenAI sidecar evaluation payload generation
- RAG query examples
- Postman collection generation
- Mock runtime server
- Smoke tests for all 15 recipe payloads
- Human-in-the-loop approval policy checks
- Read-only and write-risk test separation

## Quick start

```bash
cp .env.sample .env
vi .env

./HCMRecipeAutomation.sh check
./HCMRecipeAutomation.sh list
./HCMRecipeAutomation.sh generate-postman
./HCMRecipeAutomation.sh mock-server
```

In another terminal:

```bash
./HCMRecipeAutomation.sh run-tests
```

## Real OIC deployment flow

Place exported `.par` packages under:

```bash
packages/Payroll
packages/Benefits
```

Then run:

```bash
./HCMRecipeAutomation.sh import-packages
./HCMRecipeAutomation.sh activate-integrations
./HCMRecipeAutomation.sh create-prompt-templates
./HCMRecipeAutomation.sh run-all
```

High-risk recipe execution is skipped unless:

```bash
RUN_WRITE_RISK_TESTS=true
```

## Included recipes

### Payroll

- `PAYROLL_PRE_RUN_VALIDATION_RECIPE` - Validate payroll readiness before Calculate Payroll
- `PAYROLL_FLOW_MONITORING_RECIPE` - Monitor payroll flow status, checklist failures, and corrective actions
- `PAYROLL_RECONCILIATION_RECIPE` - Reconcile payroll results to prior period, costing, GL, payments, and payslip totals
- `PAYROLL_HDL_LOAD_TRIAGE_RECIPE` - Validate HDL payloads, submit data load, monitor status, and classify errors
- `PAYROLL_RETRO_PAY_ANALYSIS_RECIPE` - Analyze retroactive changes and expected retro pay impact
- `PAYROLL_TAX_CARD_AUDIT_RECIPE` - Detect missing or invalid payroll tax calculation cards
- `PAYROLL_ELEMENT_ENTRY_GUARDRAIL_RECIPE` - Review bonus, allowance, deduction, garnishment, and adjustment entries before processing
- `PAYROLL_COSTING_EXCEPTION_RECIPE` - Analyze payroll costing failures and missing cost-center/project values
- `PAYROLL_PAYSLIP_EXPLANATION_RECIPE` - Explain payslip changes to HR service desk with masked sensitive information
- `PAYROLL_EXECUTIVE_CONTROL_RECIPE` - Generate daily payroll control dashboard and executive summary

### Benefits

- `BENEFITS_OPEN_ENROLLMENT_READINESS_RECIPE` - Validate open enrollment setup, eligibility profiles, rates, plans, programs, and communications
- `BENEFITS_CARRIER_RECONCILIATION_RECIPE` - Reconcile HCM benefits enrollments with carrier files
- `BENEFITS_LIFE_EVENT_AUDIT_RECIPE` - Validate life events such as marriage, birth, divorce, and loss of coverage
- `BENEFITS_DEDUCTION_PAYROLL_SYNC_RECIPE` - Ensure benefits deductions flow correctly to payroll element entries
- `BENEFITS_EMPLOYEE_COPILOT_RECIPE` - Answer employee benefits questions using plan documents and enrollment data
