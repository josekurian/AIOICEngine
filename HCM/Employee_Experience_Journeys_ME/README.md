# Employee Experience (Journeys / ME) AI Automation

Module code: `EMPLOYEE_EXPERIENCE`  
Domain: `Employee Experience`  
Criticality: `Medium`

Onboarding, transition, offboarding, employee journeys, nudges, guided actions, communications, and employee self-service experiences.

## Main agents

- Journey Orchestration Agent
- Employee Copilot Agent
- Onboarding Agent
- Offboarding Agent

## Primary HCM objects

- Journeys
- Tasks
- Nudges
- Communications
- Onboarding
- Offboarding
- Employee Actions

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module EMPLOYEE_EXPERIENCE
```

## Directory layout

```text
Employee_Experience_Journeys_ME/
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
