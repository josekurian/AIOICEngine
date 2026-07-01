# HR Help Desk AI Automation

Module code: `HR_HELP_DESK`  
Domain: `Employee Experience`  
Criticality: `Medium`

HR service requests, case management, knowledge articles, SLA monitoring, triage, routing, and employee support analytics.

## Main agents

- HR Case Triage Agent
- Knowledge Retrieval Agent
- SLA Monitor Agent
- Case Resolution Agent

## Primary HCM objects

- Service Requests
- Cases
- Knowledge Articles
- SLAs
- Categories
- Routing Rules

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module HR_HELP_DESK
```

## Directory layout

```text
HR_Help_Desk/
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
