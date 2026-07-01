# Items Still Needed for a Real Production Implementation

This build accelerator provides working scaffolding, local mock execution, packaging, contracts, and runbooks. A real implementation still requires environment-specific assets.

## Fusion HCM-specific items

- Actual extract user entities and DBIs from your Fusion HCM pod
- Exact payroll, LDG, flow pattern, balance, element, and assignment metadata
- Real extract XML exported from Fusion or configured manually in Fusion
- Actual formula type contracts and DBI availability for your pod
- Formula compile and runtime test results
- WebCenter/UCM, SFTP, and PGP configuration

## OIC-specific items

- Actual OIC `.iar` or `.par` integrations
- HCM Cloud Adapter connection
- REST/SOAP flow submission connection pattern approved by your environment
- Target system connections
- Error hospital and retry framework
- OIC AI Agent registration of the tool integrations
- OIC AI prompt templates and approval workflow

## Target-specific items

- Target API or file layout
- Target acknowledgement contract
- Target reconciliation rules
- Retry/idempotency rules
- Production error contacts and support SLAs
