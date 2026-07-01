# Core HR (Global Human Resources) AI Automation

Module code: `CORE_HR`  
Domain: `Human Resources`  
Criticality: `Foundation`

Master employee/person, employment, assignment, work relationship, contact, and lifecycle records used by every downstream HCM module.

## Main agents

- CoreHR Data Quality Agent
- Employee Lifecycle Agent
- Person Data Compliance Agent
- HCM Event Router Agent

## Primary HCM objects

- Workers
- Persons
- Assignments
- Work Relationships
- Contacts
- Documents of Record
- Person Legislative Info

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module CORE_HR
```

## Directory layout

```text
Core_HR/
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
