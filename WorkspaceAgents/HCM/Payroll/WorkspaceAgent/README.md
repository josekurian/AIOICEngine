# Oracle HCM Payroll Workspace Agent for HCM Extracts and Fast Formulas

This AIOICEngine extension scaffolds a **Payroll Workspace Agent** that coordinates OIC AI Agents, sub-agents, and AI assistants to create, validate, test, audit, troubleshoot, fix errors, and monitor **Oracle HCM Extracts** and **Oracle Fast Formulas**.

Target installation path:

```bash
/Users/josekurian/AIOICEngine/WorkspaceAgents/HCM/Payroll/WorkspaceAgent
```

## Runtime model

```text
Postman / Script / Scheduler / OCI GenAI Agent / OpenAI Assistant / Business App
        |
        v
OIC REST Wrapper: POST /agent/hcm/payroll/workspace/run
        |
        v
Payroll Workspace Agent
        |
        +--> Extract Architect Agent
        +--> Extract Metadata Agent
        +--> Extract Validation Agent
        +--> Extract Runtime Monitor Agent
        +--> Fast Formula Author Agent
        +--> Fast Formula Static Analyzer Agent
        +--> Fast Formula Test Agent
        +--> Error Troubleshooter Agent
        +--> Audit & Governance Agent
        +--> Release Agent
        |
        v
OIC tools + Fusion HCM + RAG/Knowledge Graph + Approval Workflow
```

## Quick start

```bash
cp .env.sample .env
./HCMWorkspaceAgentAutomation.sh check
./HCMWorkspaceAgentAutomation.sh mock-server
```

In another terminal:

```bash
./HCMWorkspaceAgentAutomation.sh run-tests
./HCMWorkspaceAgentAutomation.sh run-action CREATE_EXTRACT_DESIGN
./HCMWorkspaceAgentAutomation.sh run-action VALIDATE_FAST_FORMULA
```
