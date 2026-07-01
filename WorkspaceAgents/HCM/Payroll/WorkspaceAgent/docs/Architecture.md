# Payroll Workspace Agent Architecture

```text
External Callers
  Postman | Scheduler | Business App | OCI GenAI Agent | OpenAI Assistant | MCP Client
        |
        v
OIC REST Wrapper: /agent/hcm/payroll/workspace/run
        |
        v
OIC AI Agent: HCM Payroll Workspace Agent
        |
        +-- Extract Architect Agent
        +-- Extract Validation Agent
        +-- Extract Runtime Monitor Agent
        +-- Fast Formula Author Agent
        +-- Fast Formula Static Analyzer Agent
        +-- Error Troubleshooter Agent
        +-- Audit/Governance Agent
        |
        v
OIC Integrations as Tools
        |
        +-- Fusion HCM REST / HCM Extract flow tools
        +-- HCM Cloud Adapter / HDL / UCM / SFTP
        +-- OIC Knowledge Base / OpenSearch / RAG
        +-- Approval and audit integrations
```

## Sequence: HCM Extract Design to Test

```text
User Prompt
  -> Workspace Agent
  -> Extract Architect Agent
  -> RAG: user entities + extract standards
  -> Create Extract Design Spec
  -> Extract Validation Agent
  -> Approval if test submit required
  -> Submit Test Extract Flow
  -> Monitor Flow
  -> Audit Report
```

## Sequence: Fast Formula Error Remediation

```text
Formula Execution Error
  -> Workspace Agent
  -> Error Troubleshooter Agent
  -> Formula Error Catalog Search
  -> Static Analyzer Agent
  -> Recommended Fix
  -> Human Approval if draft update/compile/deploy
  -> Test Formula
  -> Release Agent
```
