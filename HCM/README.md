# AIOICEngine HCM Extension

This extension adds Oracle Fusion Cloud HCM module-level AI automation to the AIOICEngine project under `/Users/josekurian/AIOICEngine/HCM`.

The design keeps a single generic endpoint for HCM automation:

```http
POST /agent/hcm/run
```

Supported callers:

- Postman
- Shell scripts and schedulers
- OIC scheduled integrations
- External AI agents
- OCI Generative AI Agents
- Business applications
- MCP clients, when OIC integrations are registered as agentic AI tools

The HCM extension covers these module areas:

- `Core_HR` — Core HR (Global Human Resources)
- `Workforce_Structures` — Workforce Structures
- `Workforce_Lifecycle_Management` — Workforce Lifecycle Management
- `Absence_Management` — Absence Management
- `Payroll` — Payroll
- `Benefits` — Benefits
- `Compensation_Management` — Compensation Management
- `Talent_Management/Performance_Management` — Performance Management
- `Talent_Management/Talent_Review` — Talent Review
- `Talent_Management/Career_Development` — Career Development
- `Recruiting_Cloud` — Recruiting Cloud
- `Learning_Cloud` — Learning Cloud
- `Time_and_Labor` — Time and Labor
- `Workforce_Health_and_Safety` — Workforce Health and Safety
- `Employee_Experience_Journeys_ME` — Employee Experience (Journeys / ME)
- `HR_Help_Desk` — HR Help Desk
- `Security_and_Role_Management` — Security and Role Management
- `Reporting_and_Analytics` — Reporting and Analytics

## Start locally

```bash
cd /Users/josekurian/AIOICEngine
cp .env.sample .env
vi .env
./HCM/HCMAutomation.sh check
./HCM/HCMAutomation.sh mock-server
```

In another terminal:

```bash
cd /Users/josekurian/AIOICEngine
./HCM/tests/smoke/test_all_hcm_modules.sh
```

## HCM runtime model

```text
Postman / Script / Scheduler / OCI GenAI Agent / External Agent / Business App
        |
        v
OIC REST Wrapper Integration: /agent/hcm/run
        |
        v
AIOICEngine HCM Router Agent
        |
        +--> Core HR Agent
        +--> Workforce Structures Agent
        +--> Lifecycle Agent
        +--> Absence Agent
        +--> Payroll Agent
        +--> Benefits Agent
        +--> Compensation Agent
        +--> Talent Agents
        +--> Recruiting Agent
        +--> Learning Agent
        +--> Time and Labor Agent
        +--> Health and Safety Agent
        +--> Employee Experience Agent
        +--> HR Help Desk Agent
        +--> Security Agent
        +--> Reporting Agent
        |
        v
HCM REST / HCM Adapter / HDL / HCM Extracts / OIC Tools / RAG / Knowledge Graph
```
