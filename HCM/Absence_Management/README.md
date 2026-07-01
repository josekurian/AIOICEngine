# Absence Management AI Automation

Module code: `ABSENCE_MANAGEMENT`  
Domain: `Workforce Management`  
Criticality: `High`

Leave plans, accrual rules, eligibility, carry-forward, absence transactions, and payroll impact.

## Main agents

- Absence Policy Agent
- Accrual Validation Agent
- Payroll Impact Agent
- Leave Compliance Agent

## Primary HCM objects

- Absences
- Absence Plans
- Accrual Balances
- Eligibility Profiles
- Schedules
- Payroll Impacts

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module ABSENCE_MANAGEMENT
```

## Directory layout

```text
Absence_Management/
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
