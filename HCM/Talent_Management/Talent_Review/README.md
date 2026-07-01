# Talent Review AI Automation

Module code: `TALENT_REVIEW`  
Domain: `Talent Management`  
Criticality: `Medium`

Talent pools, succession planning, potential ratings, calibration, readiness, and retention risk signals.

## Main agents

- Talent Review Agent
- Succession Planning Agent
- Skills Signal Agent
- Retention Risk Agent

## Primary HCM objects

- Talent Reviews
- Talent Pools
- Succession Plans
- Potential Ratings
- Risk of Loss
- Readiness

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module TALENT_REVIEW
```

## Directory layout

```text
Talent_Management/Talent_Review/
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
