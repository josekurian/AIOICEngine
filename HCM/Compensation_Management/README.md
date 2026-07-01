# Compensation Management AI Automation

Module code: `COMPENSATION`  
Domain: `Talent Management`  
Criticality: `High`

Salary changes, compensation cycles, bonus plans, stock awards, budget allocation, approvals, and payroll handoff.

## Main agents

- Compensation Planning Agent
- Salary Change Validation Agent
- Pay Equity Agent
- Payroll Handoff Agent

## Primary HCM objects

- Salary
- Compensation Plans
- Budgets
- Bonus Allocations
- Stock Awards
- Performance Ratings
- Approvals

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module COMPENSATION
```

## Directory layout

```text
Compensation_Management/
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
