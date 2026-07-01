# AIOICEngine HCM Payroll Build Accelerator Implementation Plan

## Goal

Extend the HCM Payroll Workspace Agent into a build accelerator for complex OIC integrations that use Oracle HCM Extracts and Fast Formulas.

The build accelerator adds:

1. Metadata harvesting and catalog creation
2. Fast Formula DBI and context cataloging
3. HDL Fast Formula package generation
4. HCM Extract XML validation and packaging
5. OIC tool contracts for submit, monitor, download, transform, deliver, reconcile, and retry
6. Postman generation
7. Mock end-to-end execution
8. Approval and governance controls
9. Test payloads and smoke tests

## Target directory

```bash
/Users/josekurian/AIOICEngine/WorkspaceAgents/HCM/Payroll/WorkspaceAgent/BuildAccelerator
```

## Runtime architecture

```text
Requirement / Agent Prompt / Scheduler / Postman
        |
        v
OIC Payroll Workspace Agent
        |
        +--> Metadata Harvester
        +--> Extract XML Manager
        +--> Fast Formula HDL Packager
        +--> OIC Extract Submit Tool
        +--> OIC Extract Monitor Tool
        +--> OIC Output Download Tool
        +--> OIC Transform Tool
        +--> OIC Delivery Tool
        +--> OIC Reconciliation Tool
        +--> OIC Retry Tool
        |
        v
Audit, Reports, Knowledge Graph, RAG, Release Evidence
```

## Build phases

### Phase 1: Local accelerator validation

```bash
cp .env.build.sample .env.build
./AIOICBuildAccelerator.sh check
./AIOICBuildAccelerator.sh run-e2e-mock
```

### Phase 2: Fusion metadata preparation

Run metadata harvesting in MOCK first, then replace the mock provider with environment-approved metadata sources such as HCM REST metadata, BI Publisher reports, exported HCM Extract XML, HDL files, or secured reference extracts.

```bash
./AIOICBuildAccelerator.sh harvest-metadata
./AIOICBuildAccelerator.sh build-dbi-catalog
```

### Phase 3: Fast Formula packaging

Create or update formula specs under `samples/formula_specs` or a project-specific folder.

```bash
./AIOICBuildAccelerator.sh package-formula samples/formula_specs/AIOIC_EXTRACT_ACTIVE_PAYROLL_EMPLOYEES.json
```

Output is created under:

```text
packages/hdl/<FORMULA_CODE>/
packages/hdl/<FORMULA_CODE>_HDL.zip
```

### Phase 4: HCM Extract XML management

Validate and package extract XML:

```bash
./AIOICBuildAccelerator.sh validate-extract-xml samples/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml
./AIOICBuildAccelerator.sh package-extract-xml samples/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml
```

The package includes XML, validation output, and manual import instructions.

### Phase 5: OIC tool implementation

Use the tool contracts in `integrations/oic_tool_contracts` to build real OIC integrations:

1. `AIOIC_HCM_EXTRACT_SUBMIT`
2. `AIOIC_HCM_EXTRACT_MONITOR`
3. `AIOIC_HCM_EXTRACT_DOWNLOAD`
4. `AIOIC_HCM_EXTRACT_TRANSFORM`
5. `AIOIC_HCM_EXTRACT_DELIVER`
6. `AIOIC_HCM_EXTRACT_RECONCILE`
7. `AIOIC_HCM_EXTRACT_RETRY`

Generate the manifest and Postman collection:

```bash
./AIOICBuildAccelerator.sh generate-oic-tools-manifest
./AIOICBuildAccelerator.sh generate-postman
```

### Phase 6: Controlled live execution

Set `.env.build` to `AIOIC_RUN_MODE=LIVE` only after endpoints, security, approvals, target connectivity, and test evidence are complete.

High-risk operations require explicit flags:

```bash
ALLOW_EXTRACT_SUBMIT=true
ALLOW_TARGET_DELIVERY=true
```

## Production guardrails

- Never log tax identifiers, bank data, or full salary details.
- Keep extract submit, delivery, retry, HDL load, and target update actions behind human approval.
- Use DEV/TEST pods first.
- Keep formula specs, extract XML, mapping specs, test payloads, and generated packages in Git.
- Store run outputs and reconciliation results under `reports` and `output/reconciliation`.
