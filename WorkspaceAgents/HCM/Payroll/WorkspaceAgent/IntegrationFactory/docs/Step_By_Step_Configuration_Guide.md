# Step-by-Step Configuration Guide

## 1. Install
```bash
./install_into_aioicengine.sh
cd /Users/josekurian/AIOICEngine/WorkspaceAgents/HCM/Payroll/WorkspaceAgent/IntegrationFactory
cp .env.factory.sample .env.factory
vi .env.factory
```

## 2. Validate and scaffold
```bash
./HCMIntegrationFactory.sh check
./HCMIntegrationFactory.sh list-projects
./HCMIntegrationFactory.sh list-integrations
./HCMIntegrationFactory.sh scaffold-projects
./HCMIntegrationFactory.sh scaffold-packages
./HCMIntegrationFactory.sh generate-postman
```

## 3. Configure Fusion HCM Extracts
1. Create HCM Extract in Fusion HCM.
2. Define data groups, records, attributes and filters.
3. Add Fast Formula derived attributes where needed.
4. Add delivery option type WebCenter Content.
5. Enter a unique Integration Name such as `AIOIC_PAYROLL_DELTA_UCM`.
6. Validate and submit the extract.
7. Store the output XSD/schema in `metadata/extract_schemas/`.

## 4. Configure OIC HCM Adapter bulk receive
1. Create a scheduled orchestration integration.
2. Add schedule parameter `lastProcessedDocumentId`, default `0`.
3. Add HCM Adapter invoke and choose Receive Files / Extract Bulk Data.
4. Enter the Fusion HCM Extract Integration Name.
5. Map schedule parameter to `lastProcessedDocumentId`.
6. Use Stage File to read the returned file reference in segments.
7. Transform and deliver the output.
8. Assign the processed document id back to the schedule parameter.

## 5. Configure BIP report flow
1. Create BIP data model SQL.
2. Create RTF/eText/XSL template for layout, grouping, summaries, counts and fixed-width formats.
3. Store SQL/layout assets under `samples/bip/`.
4. Create OIC invocation flow to run/download report output.
5. Route through validation, transform, delivery and reconciliation.

## 6. Configure Fast Formula flow
1. Draft Fast Formula in `samples/fast_formulas/`.
2. Create HDL `FastFormula.dat` package.
3. Load with HCM Data Loader in DEV.
4. Compile/test in Fusion HCM.
5. Store evidence in `reports/`.

## 7. Configure inbound Payroll/Benefits projects
1. Create REST trigger.
2. Validate payload and classify risk.
3. Require human approval for Payroll/Benefits write actions.
4. Generate HDL or call approved HCM REST resource.
5. Monitor import/load or REST response.
6. Reconcile and create audit evidence.

## 8. Test
```bash
./HCMIntegrationFactory.sh run-tests
./HCMIntegrationFactory.sh run-e2e-mock
```

## 9. Deploy to real OIC
Add real exported OIC `.par`/`.iar` files into `packages/oic_par/`. The kit includes placeholders for import/activation; actual import requires your OIC URL, credentials and integration identifiers.
