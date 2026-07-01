# Workforce Structures AI Automation

Module code: `WORKFORCE_STRUCTURES`  
Domain: `Human Resources`  
Criticality: `Foundation`

Legal entities, business units, departments, locations, grades, jobs, positions, and reporting structures that drive reporting, security, and approvals.

## Main agents

- Workforce Structure Design Agent
- Hierarchy Validation Agent
- Security Impact Agent
- Reporting Readiness Agent

## Primary HCM objects

- Legal Entities
- Business Units
- Departments
- Jobs
- Positions
- Grades
- Locations

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module WORKFORCE_STRUCTURES
```

## Directory layout

```text
Workforce_Structures/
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
