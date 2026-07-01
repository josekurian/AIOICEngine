# Workforce Lifecycle Management AI Automation

Module code: `WORKFORCE_LIFECYCLE`  
Domain: `Human Resources`  
Criticality: `High`

Hire, rehire, transfer, promotion, assignment change, manager change, global transfer, and termination process automation.

## Main agents

- Lifecycle Event Agent
- Approval Alignment Agent
- Downstream Sync Agent
- Exception Agent

## Primary HCM objects

- Hires
- Transfers
- Promotions
- Assignments
- Managers
- Terminations
- Approvals

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module WORKFORCE_LIFECYCLE
```

## Directory layout

```text
Workforce_Lifecycle_Management/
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
