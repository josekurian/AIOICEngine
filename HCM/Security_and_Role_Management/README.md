# Security and Role Management AI Automation

Module code: `SECURITY_ROLE_MANAGEMENT`  
Domain: `Common Technologies`  
Criticality: `Critical`

Role-based access, aggregate privileges, duty roles, data roles, security profiles, SoD analysis, and migration security governance.

## Main agents

- HCM Security Agent
- Role Mining Agent
- SoD Compliance Agent
- Access Review Agent

## Primary HCM objects

- Job Roles
- Duty Roles
- Data Roles
- Security Profiles
- Privileges
- User Provisioning
- SoD Rules

## Run module tests

```bash
cd /Users/josekurian/AIOICEngine
EXECUTION_MODE=MOCK ./HCM/HCMAutomation.sh run-module SECURITY_ROLE_MANAGEMENT
```

## Directory layout

```text
Security_and_Role_Management/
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
