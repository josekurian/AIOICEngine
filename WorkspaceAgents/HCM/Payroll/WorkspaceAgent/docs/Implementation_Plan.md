# Oracle HCM Payroll Workspace Agent Implementation Plan

## 1. Objective

Create an **Oracle HCM Payroll Workspace Agent** inside AIOICEngine to coordinate specialized AI agents and OIC tools for **HCM Extracts** and **Fast Formulas**. The agent supports create, validate, test, audit, troubleshoot, fix-error, monitor, and release workflows.

## 2. Source-aligned design baseline

Oracle Fast Formula is used to express HCM business logic with database information and simple mathematical functions. Oracle documents payroll use cases such as payroll calculations, skip rules, element-entry validation, proration, people selection, HCM Data Loader transformation, and payment method preferences. Formulas are also used in benefits, compensation, and time and labor.

Oracle HCM Extracts include extract components such as data groups, records, attributes, delivery options, validation, preview, submission, review of run details, diagnostics, enhanced extracts, filtering/delivery, flow patterns, encrypted transfer, HDL extracts, benefits data extracts, salary extracts, talent extracts, and time repository extracts.

## 3. Workspace Agent responsibilities

1. Route user requests to the correct sub-agent.
2. Retrieve RAG context from Oracle docs, internal runbooks, DBI catalogs, user entity catalogs, error logs, and past remediation records.
3. Create extract design specs from natural-language requirements.
4. Validate extract design before build or production schedule.
5. Generate Fast Formula drafts with safe defaults and test cases.
6. Perform static formula linting before compile/deploy.
7. Diagnose extract and formula runtime failures.
8. Prepare safe remediation plans.
9. Route write-risk actions through human approval.
10. Generate audit evidence and executive summaries.

## 4. OIC implementation

Create an OIC project named `AIOIC_HCM_PAYROLL_WORKSPACE`.

Expose one REST wrapper integration:

```http
POST /agent/hcm/payroll/workspace/run
```

Inside the wrapper:

1. Validate input JSON.
2. Derive risk level and approval requirement.
3. Invoke the OIC AI Agent action with `HCM_PAYROLL_WORKSPACE_ROUTER|01.00.0000`.
4. Allow the AI Agent to call registered OIC integrations as tools.
5. Return structured JSON response.
6. Write audit evidence.

## 5. Tool integrations to build

- `SearchKnowledgeBaseTool`
- `DiscoverExtractMetadataTool`
- `CreateExtractDesignSpecTool`
- `ValidateExtractDefinitionTool`
- `SubmitExtractFlowTool`
- `GetExtractRunDetailsTool`
- `DownloadExtractLogsTool`
- `GetFastFormulaMetadataTool`
- `CreateFastFormulaDraftTool`
- `StaticAnalyzeFastFormulaTool`
- `CompileFastFormulaTool`
- `TestFastFormulaTool`
- `DiagnoseFormulaExecutionErrorTool`
- `CreateHumanApprovalTaskTool`
- `GenerateAuditReportTool`

## 6. Fast Formula guardrails

- Every DBI likely to be nullable has a `DEFAULT FOR` statement.
- Every execution path initializes returned variables.
- Division operations guard denominator zero.
- `TO_NUMBER` conversions guard invalid numeric values.
- `WHILE` loops have explicit termination and iteration caps.
- Called formulas exist and input/output types match.
- Recursive calls are blocked.
- Formula call chains are reviewed for excessive depth.
- Return variables match formula type expectations.

## 7. HCM Extract guardrails

- Data group hierarchy is valid.
- Root user entity matches the population.
- Data group connections are documented.
- Records and attributes map to business requirements.
- Runtime parameters include effective date where appropriate.
- Criteria formulas are tested.
- Delivery options are encrypted for sensitive data.
- Changes-only/baseline behavior is documented.
- High-volume extracts include performance and chunking guidance.
- Diagnostic and rollback plan exist.

## 8. Testing strategy

- Static validation: JSON, OpenAPI, shell, Python.
- Formula linting: DBI defaults, initialization, loops, type conversions, return variables.
- Extract design validation: data groups, user entities, parameters, delivery, security.
- Mock runtime tests: every action code.
- OIC contract tests: request/response schema.
- RAG tests: retrieve expected Oracle/internal reference chunks.
- Approval tests: write-risk action blocked unless approved.
- Integration tests: DEV/TEST Fusion HCM extract and formula tools.
- Regression tests: full test suite on every recipe and agent release.

## 9. Deployment phases

1. Local mock workspace.
2. OIC wrapper integration and prompt templates.
3. RAG/knowledge base ingestion.
4. Read-only tool integrations.
5. Formula lint/test tools.
6. Extract monitor/diagnostics tools.
7. Human approval workflow.
8. Controlled DEV write actions.
9. TEST environment release gates.
10. Production monitoring and governance.
