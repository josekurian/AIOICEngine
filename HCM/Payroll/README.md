# Payroll AI Automation

Module code: `PAYROLL`  
Domain: `Payroll`  
Criticality: `Critical`

Payroll calculation, element entries, balances, calculation cards, payroll flows, payslips, costing, reconciliation, compliance, and audit.

## Main agents

- Payroll Validation Agent
- Payroll Reconciliation Agent
- Payroll Compliance Agent
- Payroll Audit Agent
- Payroll Exception Agent

## Primary HCM objects

- Payroll Flows
- Element Entries
- Calculation Cards
- Payroll Relationships
- Balances
- Payslips
- Costing
- Payment Methods

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module PAYROLL
```

## Directory layout

```text
Payroll/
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
