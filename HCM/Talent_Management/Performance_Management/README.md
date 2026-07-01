# Performance Management AI Automation

Module code: `PERFORMANCE_MANAGEMENT`  
Domain: `Talent Management`  
Criticality: `Medium`

Goal setting, check-ins, performance documents, ratings, calibration inputs, and compensation handoff.

## Main agents

- Performance Cycle Agent
- Goal Quality Agent
- Rating Calibration Agent
- Compensation Signal Agent

## Primary HCM objects

- Goals
- Performance Documents
- Ratings
- Check-ins
- Feedback
- Compensation Inputs

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module PERFORMANCE_MANAGEMENT
```

## Directory layout

```text
Talent_Management/Performance_Management/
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
