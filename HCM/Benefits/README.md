# Benefits AI Automation

Module code: `BENEFITS`  
Domain: `Human Resources`  
Criticality: `High`

Benefit programs, plan enrollments, life events, open enrollment, eligibility, deductions, and carrier integrations.

## Main agents

- Benefits Eligibility Agent
- Open Enrollment Agent
- Carrier Reconciliation Agent
- Life Event Agent

## Primary HCM objects

- Programs
- Plans
- Options
- Enrollments
- Life Events
- Eligibility
- Carrier Files
- Deductions

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module BENEFITS
```

## Directory layout

```text
Benefits/
  docs/
  config/
  integrations/wrappers/
  integrations/tools/
  metadata/
  kg/
  rag/
  tests/payloads/
  reports/
  approvals/
```
