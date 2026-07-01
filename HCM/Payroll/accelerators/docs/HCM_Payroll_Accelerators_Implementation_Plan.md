
# HCM Payroll Accelerators and Recipes Implementation Plan

## Objective

Build a reusable set of Oracle Integration recipes and accelerator-style packages that allow Postman, shell scripts, schedulers, external agents, OCI GenAI Agents, and business applications to invoke HCM Payroll AI automation through a common OIC REST wrapper endpoint.

## Reference architecture

```text
Caller: Postman / Script / Scheduler / External Agent / OCI GenAI Agent / Business App
        |
        v
OIC REST Wrapper Integration: /agent/hcm/payroll/accelerator/run
        |
        v
OIC AI Agent Action
        |
        v
HCM Payroll Accelerator Agent
        |
        +--> Payroll Validation Tools
        +--> Payroll Reconciliation Tools
        +--> HCM HDL Tools
        +--> RAG / Knowledge Base Search Tools
        +--> OIC Fault Remediation Tools
        +--> Human Approval Tools
```

## Accelerator/recipe build sequence

1. Define the business outcome and package type.
2. Define required OIC integrations and REST wrapper endpoints.
3. Define connection, lookup, library, certificate, and schedule dependencies.
4. Create prompt templates and map runtime payload variables.
5. Register eligible integrations as OIC AI Agent tools.
6. Build RAG knowledge sources for policies, calendars, country rules, SOPs, and known errors.
7. Import `.par` packages through the OIC Developer API.
8. Configure resources in the OIC Configuration Editor or approved automation.
9. Activate integrations.
10. Run mock tests, smoke tests, and write-risk approval tests.
11. Publish OpenAPI schema for external agents.
12. Capture run reports, exceptions, and governance evidence.

## Safety controls

- Read-only use cases run by default.
- Write-risk use cases require `RUN_WRITE_RISK_TESTS=true`.
- Payroll data updates require `REQUIRE_HUMAN_APPROVAL_FOR_WRITE_ACTIONS=true`.
- Employee-level details must be masked in executive summaries.
- Auto-remediation is disabled by default.

## Test strategy

- Schema validation for payloads.
- Mock endpoint validation.
- OIC wrapper endpoint smoke tests.
- Negative tests for missing payrollName, missing payPeriod, unknown acceleratorCode, and write-risk mode without approval.
- Regression tests for all read-only payloads.
- UAT tests with masked or synthetic payroll data.
