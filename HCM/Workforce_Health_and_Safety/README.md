# Workforce Health and Safety AI Automation

Module code: `WORKFORCE_HEALTH_SAFETY`  
Domain: `Workforce Management`  
Criticality: `Medium`

Workplace incidents, risk assessments, corrective actions, safety compliance, and training tie-ins.

## Main agents

- Safety Incident Agent
- Risk Assessment Agent
- Corrective Action Agent
- Safety Compliance Agent

## Primary HCM objects

- Incidents
- Hazards
- Risk Assessments
- Corrective Actions
- Safety Training
- Compliance Reports

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module WORKFORCE_HEALTH_SAFETY
```

## Directory layout

```text
Workforce_Health_and_Safety/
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
