# Time and Labor AI Automation

Module code: `TIME_AND_LABOR`  
Domain: `Workforce Management`  
Criticality: `High`

Time entry, time card approval, schedules, overtime, shift differential, payroll transfer, and labor costing.

## Main agents

- Time Validation Agent
- Overtime Policy Agent
- Payroll Transfer Agent
- Time Exception Agent

## Primary HCM objects

- Time Cards
- Time Entries
- Schedules
- Approvals
- Overtime
- Shift Differentials
- Payroll Transfer

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module TIME_AND_LABOR
```

## Directory layout

```text
Time_and_Labor/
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
