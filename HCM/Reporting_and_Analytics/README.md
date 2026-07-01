# Reporting and Analytics AI Automation

Module code: `REPORTING_ANALYTICS`  
Domain: `Analytics`  
Criticality: `High`

OTBI, BI Publisher, HCM Extracts, dashboards, executive summaries, data reconciliation, and analytics governance.

## Main agents

- Reporting Discovery Agent
- Analytics QA Agent
- Executive Summary Agent
- Extract Automation Agent

## Primary HCM objects

- OTBI Analyses
- BI Publisher Reports
- HCM Extracts
- Dashboards
- KPIs
- Reconciliation Reports

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module REPORTING_ANALYTICS
```

## Directory layout

```text
Reporting_and_Analytics/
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
