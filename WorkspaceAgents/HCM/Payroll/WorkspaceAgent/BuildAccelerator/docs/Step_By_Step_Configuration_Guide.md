# Step-by-Step Configuration Guide

## 1. Install the build accelerator

```bash
cd ~/Downloads
unzip AIOICEngine_HCM_Payroll_Build_Accelerator_Kit.zip
cd AIOICEngine_HCM_Payroll_Build_Accelerator_Kit
./install_into_aioicengine.sh
```

Go to the build accelerator directory:

```bash
cd /Users/josekurian/AIOICEngine/WorkspaceAgents/HCM/Payroll/WorkspaceAgent/BuildAccelerator
cp .env.build.sample .env.build
```

## 2. Configure Fusion HCM access

Edit `.env.build`:

```bash
FUSION_HCM_HOST="https://yourpod.fa.ocs.oraclecloud.com"
FUSION_HCM_USERNAME="svc_oic_hcm_extract"
FUSION_HCM_PASSWORD="<store securely or inject from vault>"
FUSION_HCM_AUTH_MODE="BASIC"
```

Recommended service account permissions:

- Read HCM Extract definitions and run details
- Submit approved extract flows, if allowed
- Read WebCenter/UCM extract output, if delivery uses UCM
- Access only required payroll LDGs and business units
- No broad HR superuser permissions for runtime tools

## 3. Configure OIC access

Edit `.env.build`:

```bash
OIC_HOST="https://your-oic.integration.region.ocp.oraclecloud.com"
OIC_AUTH_MODE="OAUTH"
OIC_CLIENT_ID="<client id>"
OIC_CLIENT_SECRET="<client secret>"
OIC_SCOPE="<OIC scope>"
OIC_TOKEN_URL="https://identity-domain/oauth2/v1/token"
```

The invoking identity needs the OIC invoker permission for activated REST wrapper integrations.

## 4. Configure HCM Extract defaults

```bash
LEGISLATIVE_DATA_GROUP="US Legislative Data Group"
PAYROLL_NAME="US Biweekly Payroll"
EXTRACT_NAME="AIOIC Payroll Employee Delta Extract"
EXTRACT_FLOW_PATTERN="AIOIC Payroll Employee Delta Extract"
EXTRACT_DELIVERY_TYPE="WebCenter Content"
EXTRACT_OUTPUT_TYPE="CSV"
```

Use your real extract flow pattern name after the HCM Extract is configured and validated.

## 5. Configure WebCenter/UCM delivery

If the HCM Extract writes output to WebCenter Content:

```bash
UCM_ACCOUNT="hcm/dataloader/import"
UCM_SECURITY_GROUP="FAFusionImportExport"
UCM_DOCUMENT_AUTHOR="AIOICEngine"
```

For sensitive payroll files, use encryption and establish PGP key management. Keep encrypted files and private keys outside source control.

## 6. Configure Fast Formula HDL packaging

Formula spec files live in:

```text
samples/formula_specs/
```

Each formula spec must include:

```json
{
  "formulaName": "AIOIC Extract Active Payroll Employees",
  "formulaCode": "AIOIC_EXTRACT_ACTIVE_PAYROLL_EMPLOYEES",
  "formulaType": "Extract Rule",
  "effectiveStartDate": "1951/01/01",
  "sourceSystemOwner": "AIOICENGINE",
  "sourceSystemId": "AIOIC_EXTRACT_ACTIVE_PAYROLL_EMPLOYEES",
  "formulaText": "..."
}
```

Generate HDL:

```bash
./AIOICBuildAccelerator.sh package-sample-formulas
```

Upload the resulting ZIP through your approved HDL process or OIC HDL load integration.

## 7. Configure HCM Extract XML packaging

Place exported or designed extract XML under:

```text
samples/extract_xml/
```

Validate:

```bash
./AIOICBuildAccelerator.sh validate-extract-xml samples/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml
```

Package for import control:

```bash
./AIOICBuildAccelerator.sh package-extract-xml samples/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml
```

The package is created under:

```text
packages/extract_xml/
```

## 8. Configure OIC tool integrations

Create these OIC REST-triggered integrations:

| Tool | Purpose | Risk |
|---|---|---|
| AIOIC_HCM_EXTRACT_SUBMIT | Submit approved HCM Extract flow | High |
| AIOIC_HCM_EXTRACT_MONITOR | Poll flow status and tasks | Low |
| AIOIC_HCM_EXTRACT_DOWNLOAD | Retrieve output file from UCM/SFTP | Low |
| AIOIC_HCM_EXTRACT_TRANSFORM | Transform extract output | Low |
| AIOIC_HCM_EXTRACT_DELIVER | Deliver to REST/SFTP target | High |
| AIOIC_HCM_EXTRACT_RECONCILE | Compare counts and acknowledgements | Low |
| AIOIC_HCM_EXTRACT_RETRY | Retry failed stage safely | Medium |

Generate tool manifest:

```bash
./AIOICBuildAccelerator.sh generate-oic-tools-manifest
```

## 9. Configure approval controls

High-risk actions require explicit flags:

```bash
ALLOW_EXTRACT_SUBMIT=true
ALLOW_TARGET_DELIVERY=true
```

Use these only in DEV/TEST until human approval, audit logging, rollback, and reconciliation are verified.

## 10. Run the local end-to-end mock

```bash
./AIOICBuildAccelerator.sh run-e2e-mock
```

Expected outputs:

```text
metadata/harvested/fusion_hcm_metadata_catalog.json
metadata/catalogs/fast_formula_dbi_context_catalog.json
packages/hdl/*_HDL.zip
packages/extract_xml/*_ExtractDefinitionPackage.zip
output/extracts/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.csv
output/transformed/target_payroll_extract.json
output/reconciliation/reconciliation_report.json
postman/AIOIC_HCM_Payroll_Build_Accelerator.postman_collection.json
```

## 11. Move from MOCK to LIVE safely

Recommended order:

1. Run all steps in MOCK.
2. Run metadata harvesting against DEV sources only.
3. Import and compile formulas manually or through approved HDL automation.
4. Import extract XML manually in Fusion HCM and validate it.
5. Activate OIC submit, monitor, download, transform, deliver, reconcile, and retry tools.
6. Use Postman to call monitor/download first.
7. Enable submit only after approval.
8. Enable delivery only after target test approval.
9. Run reconciliation before closing the run.
10. Review audit and logs.
