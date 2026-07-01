# AIOICEngine Frontend API Documentation

This document is generated from `public/assets/data/api-catalog.json`. It is also rendered inside the frontend under **API Documentation**.


## AIAgentFactory


### Create Agent Definition

**Method:** `POST`  
**Path:** `/engines/agents/create`  
**Tags:** Agent Factory

Creates a draft agent definition, sub-agent routing model, tool manifest, and prompt template binding.

**Request sample**

```json
{
  "agentName": "Payroll Extract Architect Agent",
  "module": "Payroll",
  "tools": [
    "SearchKnowledgeBaseTool",
    "ValidateExtractDefinitionTool"
  ]
}
```

**Response sample**

```json
{
  "status": "AGENT_DRAFT_CREATED",
  "agentId": "AGT-1001"
}
```


### Run Agent

**Method:** `POST`  
**Path:** `/engines/agents/run`  
**Tags:** Agent Factory

Runs a selected agent or sub-agent with a prompt, payload, and tool-selection policy.

**Request sample**

```json
{
  "agentId": "AGT-1001",
  "prompt": "Validate this extract design.",
  "payload": {
    "extractName": "AIOIC_PAYROLL_DELTA"
  }
}
```

**Response sample**

```json
{
  "status": "COMPLETED",
  "summary": "Extract design validation completed."
}
```


## AIMemoryEngine


### Query Memory

**Method:** `POST`  
**Path:** `/engines/memory/query`  
**Tags:** Memory

Searches project memory, past runs, decisions, error fixes, and implementation patterns.

**Request sample**

```json
{
  "query": "previous fixes for uninitialized variable formula errors",
  "module": "Payroll"
}
```

**Response sample**

```json
{
  "matches": [
    {
      "title": "Formula DEFAULT FOR fix",
      "confidence": 0.94
    }
  ]
}
```


### Save Memory Item

**Method:** `POST`  
**Path:** `/engines/memory/upsert`  
**Tags:** Memory

Stores reusable error fixes, design decisions, approval outcomes, mapping rules, and RAG feedback.

**Request sample**

```json
{
  "memoryType": "ERROR_FIX",
  "title": "Formula DEFAULT FOR fix",
  "content": "Add DEFAULT FOR for nullable DBIs."
}
```

**Response sample**

```json
{
  "status": "SAVED",
  "memoryId": "MEM-1001"
}
```


## AIRulesEngineO


### Evaluate AI Rules

**Method:** `POST`  
**Path:** `/engines/rules/evaluate`  
**Tags:** Rules, Governance

Evaluates governance, approval, masking, risk, and retry rules for a selected HCM automation run.

**Request sample**

```json
{
  "ruleSet": "HCM_PAYROLL_WRITE_GUARDRAILS",
  "context": {
    "action": "SUBMIT_PAYROLL_FLOW",
    "riskLevel": "HIGH",
    "mode": "AUTO_EXECUTE_LOW_RISK"
  }
}
```

**Response sample**

```json
{
  "decision": "BLOCK",
  "reason": "High-risk payroll action requires human approval."
}
```


### List Rulesets

**Method:** `GET`  
**Path:** `/engines/rules`  
**Tags:** Rules

Lists configured rulesets for payroll, benefits, security, masking, retry, and approval governance.

**Request sample**

```json
{}
```

**Response sample**

```json
{
  "rulesets": [
    "HCM_PAYROLL_WRITE_GUARDRAILS",
    "HCM_PII_MASKING",
    "HCM_RETRY_POLICY"
  ]
}
```


## Approvals


### Create Human Approval Request

**Method:** `POST`  
**Path:** `/approvals/create`  
**Tags:** Approvals

Creates a human-in-the-loop approval request for high-risk payroll or benefits actions.

**Request sample**

```json
{
  "action": "SUBMIT_PAYROLL_FLOW",
  "riskLevel": "HIGH",
  "summary": "Submit Calculate Payroll flow for US Biweekly Payroll."
}
```

**Response sample**

```json
{
  "status": "PENDING_APPROVAL",
  "approvalId": "APR-1001"
}
```


### Submit Approval Decision

**Method:** `POST`  
**Path:** `/approvals/decision`  
**Tags:** Approvals

Approves or rejects a pending automation action.

**Request sample**

```json
{
  "approvalId": "APR-1001",
  "decision": "APPROVED",
  "comment": "Reviewed and approved."
}
```

**Response sample**

```json
{
  "status": "APPROVED",
  "nextAction": "CONTINUE_AUTOMATION"
}
```


## BI Publisher


### Run BIP Report

**Method:** `POST`  
**Path:** `/tools/hcm/bip/run-report`  
**Tags:** BIP, Report

Runs a BI Publisher report for payroll or benefits extract support and returns document metadata.

**Request sample**

```json
{
  "reportPath": "/Custom/AIOIC/Payroll/PayrollAuditReport.xdo",
  "parameters": {
    "P_PAYROLL_NAME": "US Biweekly Payroll",
    "P_EFFECTIVE_DATE": "2026-06-15"
  }
}
```

**Response sample**

```json
{
  "status": "REPORT_READY",
  "documentId": "BIP-10001",
  "fileName": "PayrollAuditReport_20260615.csv"
}
```


### Deliver BIP Report Output

**Method:** `POST`  
**Path:** `/tools/hcm/bip/deliver`  
**Tags:** BIP, Delivery

Delivers BIP output to OIC stage, SFTP, REST API, or downstream system.

**Request sample**

```json
{
  "documentId": "BIP-10001",
  "target": "SFTP",
  "fileName": "PayrollAuditReport_20260615.csv"
}
```

**Response sample**

```json
{
  "status": "DELIVERED",
  "target": "SFTP",
  "ackId": "SFTP-ACK-10001"
}
```


## Benefits


### Run Benefits Recipe or Agent

**Method:** `POST`  
**Path:** `/agent/hcm/benefits/run`  
**Tags:** Benefits, Recipe

Runs Benefits AI automation recipes such as carrier reconciliation, open enrollment readiness, life event audit, and payroll deduction sync.

**Request sample**

```json
{
  "requestId": "BEN-REQ-2001",
  "conversationId": "BEN-OE-2026",
  "recipeCode": "BENEFITS_OPEN_ENROLLMENT_READINESS_RECIPE",
  "mode": "ANALYZE_ONLY",
  "payload": {
    "programName": "US Benefits Program",
    "planYear": "2026"
  }
}
```

**Response sample**

```json
{
  "status": "READY_WITH_WARNINGS",
  "summary": "Open enrollment setup is mostly ready; 3 rate validation warnings found.",
  "warnings": [
    "Missing communication template for one plan"
  ]
}
```


## Fast Formula


### Generate Fast Formula Draft

**Method:** `POST`  
**Path:** `/tools/hcm/fast-formula/generate`  
**Tags:** Fast Formula, Generate

Creates a Fast Formula draft from requirements and validates expected inputs, outputs, contexts, and DBIs.

**Request sample**

```json
{
  "formulaName": "AIOIC_PAYROLL_ACTIVE_EMPLOYEE_RULE",
  "formulaType": "Extract Rule",
  "requirements": "Return Y for active payroll employees in the LDG and payroll period."
}
```

**Response sample**

```json
{
  "status": "DRAFT_CREATED",
  "formulaName": "AIOIC_PAYROLL_ACTIVE_EMPLOYEE_RULE",
  "warnings": [
    "Validate DBI names in target pod before compile."
  ]
}
```


### Validate Fast Formula

**Method:** `POST`  
**Path:** `/tools/hcm/fast-formula/validate`  
**Tags:** Fast Formula, Validate

Performs static checks for common formula issues and optionally calls Fusion compile tooling when configured.

**Request sample**

```json
{
  "formulaName": "AIOIC_PAYROLL_ACTIVE_EMPLOYEE_RULE",
  "formulaText": "DEFAULT FOR PER_ASG_STATUS IS 'X'\nRETURN 'Y'"
}
```

**Response sample**

```json
{
  "status": "VALIDATED_WITH_WARNINGS",
  "issues": [
    {
      "severity": "WARN",
      "message": "No explicit input section detected."
    }
  ]
}
```


### Diagnose Formula Error

**Method:** `POST`  
**Path:** `/tools/hcm/fast-formula/diagnose`  
**Tags:** Fast Formula, Troubleshoot

Classifies formula execution or compile errors and recommends fixes.

**Request sample**

```json
{
  "formulaName": "AIOIC_PAYROLL_RULE",
  "errorText": "Uninitialized Variable used at line 24"
}
```

**Response sample**

```json
{
  "status": "DIAGNOSED",
  "rootCause": "UNINITIALIZED_VARIABLE",
  "recommendedFix": "Add DEFAULT FOR or initialize variable before use."
}
```


## HCM Extract Build


### Submit HCM Extract Flow

**Method:** `POST`  
**Path:** `/tools/hcm/extract/submit`  
**Tags:** Extract, OIC Tool

Submits an HCM Extract flow using OIC HCM Adapter, REST wrapper, or a configured HCM flow pattern tool.

**Request sample**

```json
{
  "extractName": "AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT",
  "flowInstanceName": "AIOIC_PAYROLL_EMP_DELTA_20260615",
  "parameters": {
    "EffectiveDate": "2026-06-15",
    "PayrollName": "US Biweekly Payroll"
  }
}
```

**Response sample**

```json
{
  "status": "SUBMITTED",
  "flowInstanceId": "300100987654321",
  "flowInstanceName": "AIOIC_PAYROLL_EMP_DELTA_20260615"
}
```


### Monitor HCM Extract Run

**Method:** `GET`  
**Path:** `/tools/hcm/extract/runs/{flowInstanceId}`  
**Tags:** Extract, Monitor

Returns status, checklist tasks, output document id, and errors for an HCM Extract flow instance.

**Request sample**

```json
{
  "flowInstanceId": "300100987654321"
}
```

**Response sample**

```json
{
  "status": "SUCCEEDED",
  "flowInstanceId": "300100987654321",
  "outputDocumentId": "UCMFA00012345",
  "checklist": [
    {
      "task": "Generate Data",
      "status": "SUCCEEDED"
    }
  ]
}
```


### Download HCM Extract Output

**Method:** `POST`  
**Path:** `/tools/hcm/extract/download`  
**Tags:** Extract, UCM, SFTP

Downloads an extract output from UCM/WebCenter Content, SFTP, or the configured HCM Adapter extract-bulk operation.

**Request sample**

```json
{
  "outputDocumentId": "UCMFA00012345",
  "deliveryType": "UCM",
  "fileName": "payroll_delta_20260615.zip"
}
```

**Response sample**

```json
{
  "status": "DOWNLOADED",
  "localFile": "downloads/payroll_delta_20260615.zip",
  "recordCount": 1250
}
```


## HCM Generic


### Run Generic HCM AI Automation

**Method:** `POST`  
**Path:** `/agent/hcm/run`  
**Tags:** HCM, Agent

Routes an HCM module request to the correct AIOICEngine agent, module, recipe, or integration tool.

**Request sample**

```json
{
  "requestId": "REQ-1001",
  "conversationId": "HCM-2026-001",
  "module": "PAYROLL",
  "capability": "PAYROLL_PRE_RUN_AUDIT",
  "mode": "ANALYZE_ONLY",
  "userprompt": "Validate payroll readiness for the current pay period.",
  "payload": {
    "payrollName": "US Biweekly Payroll",
    "payPeriod": "2026-06-01 to 2026-06-15"
  }
}
```

**Response sample**

```json
{
  "status": "NEEDS_REVIEW",
  "summary": "Validation completed with blockers and warnings.",
  "riskLevel": "MEDIUM",
  "agentActions": [
    "Selected Payroll Validation Agent",
    "Checked RAG policy",
    "Prepared exception summary"
  ]
}
```


## Inbound


### Load HDL Inbound File

**Method:** `POST`  
**Path:** `/tools/inbound/hdl/load`  
**Tags:** Inbound, HDL

Uploads, imports, monitors, and summarizes HCM Data Loader files such as element entries or benefits data.

**Request sample**

```json
{
  "fileName": "ElementEntries_20260615.zip",
  "loadType": "ElementEntry",
  "validateOnly": false
}
```

**Response sample**

```json
{
  "status": "COMPLETED_WITH_ERRORS",
  "loadedRecords": 198,
  "failedRecords": 2
}
```


### Process Target Acknowledgement

**Method:** `POST`  
**Path:** `/tools/inbound/ack/process`  
**Tags:** Inbound, ACK

Processes downstream ACK files or API responses and triggers reconciliation and retry if needed.

**Request sample**

```json
{
  "ackFile": "ack/payroll_vendor_ack_20260615.csv",
  "relatedRunId": "RUN-1001"
}
```

**Response sample**

```json
{
  "status": "ACK_PROCESSED",
  "accepted": 1248,
  "rejected": 2,
  "retryRequired": true
}
```


## Knowledge + RAG


### Run RAG Query

**Method:** `POST`  
**Path:** `/rag/query`  
**Tags:** RAG, Knowledge

Searches HCM payroll/benefits policies, extract runbooks, Fast Formula examples, and OIC troubleshooting documents.

**Request sample**

```json
{
  "SemanticSearchQuery": "How should I troubleshoot HCM Extract output delivery failure?",
  "TextSearchQuery": "HCM Extract delivery WebCenter SFTP failure",
  "maxResults": 5,
  "augmentResponseWithSurroundingTextChunksCount": 2
}
```

**Response sample**

```json
{
  "status": "RESULTS_FOUND",
  "results": [
    {
      "source": "HCM Extract Runbook",
      "snippet": "Check delivery option, UCM document id, and integration name."
    }
  ]
}
```


### Knowledge Graph Search

**Method:** `POST`  
**Path:** `/kg/search`  
**Tags:** KG

Searches relationships between integrations, extracts, formulas, reports, connections, schedules, packages, and errors.

**Request sample**

```json
{
  "entityType": "Integration",
  "query": "Payroll Extract Bulk Receive dependencies"
}
```

**Response sample**

```json
{
  "nodes": [
    {
      "id": "AIOIC_PAY_EXTRACT_BULK_RECEIVE",
      "type": "Integration"
    }
  ],
  "edges": [
    {
      "from": "Integration",
      "to": "Connection",
      "label": "USES"
    }
  ]
}
```


## OIC Packages


### Import OIC Package

**Method:** `POST`  
**Path:** `/oic/packages/import`  
**Tags:** OIC, Package

Imports a real exported OIC .par package when connected to OIC; mock mode returns a simulated import result.

**Request sample**

```json
{
  "packageFile": "AIOIC_HCM_PAYROLL_OUTBOUND_PKG.par",
  "mode": "VALIDATE_ONLY"
}
```

**Response sample**

```json
{
  "status": "VALIDATED",
  "packageName": "AIOIC_HCM_PAYROLL_OUTBOUND_PKG"
}
```


### Activate OIC Integration

**Method:** `POST`  
**Path:** `/oic/integrations/activate`  
**Tags:** OIC, Activation

Activates a selected integration after connection configuration and validation.

**Request sample**

```json
{
  "integrationId": "AIOIC_HCM_EXTRACT_BULK_RECEIVE|01.00.0000"
}
```

**Response sample**

```json
{
  "status": "ACTIVATED",
  "integrationId": "AIOIC_HCM_EXTRACT_BULK_RECEIVE|01.00.0000"
}
```


## Observability


### List Automation Runs

**Method:** `GET`  
**Path:** `/observability/runs`  
**Tags:** Observability

Lists recent automation runs, statuses, durations, agents, exceptions, and links to audit logs.

**Request sample**

```json
{}
```

**Response sample**

```json
{
  "runs": [
    {
      "runId": "RUN-1001",
      "status": "COMPLETED",
      "durationMs": 1240,
      "module": "Payroll"
    }
  ]
}
```


### Root Cause Analysis

**Method:** `POST`  
**Path:** `/observability/root-cause`  
**Tags:** RCA

Performs RCA on integration errors, extract failures, formula errors, and delivery/reconciliation issues.

**Request sample**

```json
{
  "runId": "RUN-1001",
  "errorText": "Target rejected two records due to invalid department code."
}
```

**Response sample**

```json
{
  "status": "DIAGNOSED",
  "rootCause": "REFERENCE_DATA_MISMATCH",
  "recommendedFix": "Update department mapping lookup and retry rejected records."
}
```


## Outbound


### Transform Extract Output

**Method:** `POST`  
**Path:** `/tools/outbound/transform`  
**Tags:** Outbound, Transform

Transforms HCM Extract or BIP output into target system format and validates schema, counts, and control totals.

**Request sample**

```json
{
  "sourceFile": "downloads/payroll_delta.csv",
  "mappingName": "PAYROLL_VENDOR_V1",
  "targetFormat": "CSV"
}
```

**Response sample**

```json
{
  "status": "TRANSFORMED",
  "outputFile": "outbound/payroll_vendor_v1.csv",
  "sourceCount": 1250,
  "targetCount": 1250
}
```


### Deliver Outbound File or Payload

**Method:** `POST`  
**Path:** `/tools/outbound/deliver`  
**Tags:** Outbound, Delivery

Sends transformed output to SFTP, REST, queue, object storage, or target business application.

**Request sample**

```json
{
  "outputFile": "outbound/payroll_vendor_v1.csv",
  "targetConnection": "PAYROLL_VENDOR_SFTP"
}
```

**Response sample**

```json
{
  "status": "DELIVERED",
  "deliveryId": "DLV-1001",
  "targetAck": "ACCEPTED"
}
```


### Reconcile Outbound Integration

**Method:** `POST`  
**Path:** `/tools/outbound/reconcile`  
**Tags:** Reconciliation

Compares source count, transformed count, delivered count, accepted count, rejected count, and control totals.

**Request sample**

```json
{
  "runId": "RUN-1001",
  "sourceCount": 1250,
  "transformedCount": 1250,
  "acceptedCount": 1248,
  "rejectedCount": 2
}
```

**Response sample**

```json
{
  "status": "RECONCILED_WITH_EXCEPTIONS",
  "difference": 2,
  "exceptions": [
    {
      "code": "TARGET_REJECT",
      "count": 2
    }
  ]
}
```


## Payroll


### Run Payroll Recipe or Agent

**Method:** `POST`  
**Path:** `/agent/hcm/payroll/run`  
**Tags:** Payroll, Recipe

Runs payroll AI automation recipes including pre-run validation, reconciliation, flow monitoring, payslip explanation, and costing analysis.

**Request sample**

```json
{
  "requestId": "PAY-REQ-1001",
  "conversationId": "PAYROLL-JUNE-2026",
  "recipeCode": "PAYROLL_PRE_RUN_VALIDATION_RECIPE",
  "mode": "ANALYZE_ONLY",
  "payrollName": "US Biweekly Payroll",
  "payload": {
    "includeCalculationCards": true,
    "includeTimeCards": true,
    "includeAbsences": true
  }
}
```

**Response sample**

```json
{
  "status": "NEEDS_REVIEW",
  "summary": "4 unapproved time cards and 2 missing tax cards found.",
  "exceptions": [
    {
      "type": "TIME_CARD_PENDING",
      "count": 4
    }
  ],
  "humanApprovalRequired": false
}
```


## Payroll Workspace


### Run Payroll Workspace Agent

**Method:** `POST`  
**Path:** `/agent/hcm/payroll/workspace/run`  
**Tags:** Workspace, Extract, Formula

Coordinates sub-agents for HCM Extracts, Fast Formulas, BIP Reports, troubleshooting, audit, and release tasks.

**Request sample**

```json
{
  "requestId": "WS-1001",
  "action": "CREATE_EXTRACT_DESIGN",
  "mode": "SUGGEST_ACTION",
  "userprompt": "Create an extract design for payroll employee delta export to SFTP.",
  "payload": {
    "extractName": "AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT",
    "targetSystem": "Payroll Vendor"
  }
}
```

**Response sample**

```json
{
  "status": "DESIGN_READY",
  "summary": "Extract design spec created with data groups, records, attributes, delivery and tests.",
  "artifacts": [
    "extract_spec.json",
    "formula_requirements.md"
  ]
}
```


## Recipes


### Run HCM Recipe

**Method:** `POST`  
**Path:** `/recipes/hcm/run`  
**Tags:** Recipe

Runs a recipe from the HCM Recipe Library, including Payroll and Benefits recipes.

**Request sample**

```json
{
  "recipeCode": "PAYROLL_RECONCILIATION_RECIPE",
  "mode": "ANALYZE_ONLY",
  "payload": {
    "payPeriod": "2026-06-01 to 2026-06-15"
  }
}
```

**Response sample**

```json
{
  "status": "COMPLETED",
  "summary": "Payroll reconciliation completed with 2 exceptions."
}
```


## Testing


### Run Test Suite

**Method:** `POST`  
**Path:** `/testing/run-suite`  
**Tags:** Testing

Runs smoke, contract, RAG, agent-routing, and approval guardrail tests.

**Request sample**

```json
{
  "suite": "HCM_PAYROLL_CORE_SMOKE",
  "mode": "MOCK"
}
```

**Response sample**

```json
{
  "status": "PASSED",
  "total": 18,
  "passed": 18,
  "failed": 0
}
```
