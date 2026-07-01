# Recruiting Cloud AI Automation

Module code: `RECRUITING`  
Domain: `Talent Acquisition`  
Criticality: `High`

Job requisitions, candidates, interviews, offers, onboarding handoff, external job board integrations, and candidate experience.

## Main agents

- Recruiting Operations Agent
- Candidate Screening Support Agent
- Offer Validation Agent
- Job Board Integration Agent

## Primary HCM objects

- Requisitions
- Candidates
- Applications
- Interviews
- Offers
- Job Boards
- Onboarding Handoff

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module RECRUITING
```

## Directory layout

```text
Recruiting_Cloud/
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
