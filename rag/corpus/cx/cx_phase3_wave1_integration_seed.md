# Oracle CX Phase 3 Wave 1 Integration Seed

Wave 1 implements the sales, CPQ, quote-to-order, and order visibility integration contracts for CX automation.

## Integrations

- CX-OIC-001 Lead Capture and Enrichment: inbound lead normalization, enrichment, duplicate detection, and Oracle Sales lead upsert readiness.
- CX-OIC-002 Account and Contact Master Sync: governed account/contact synchronization with duplicate and survivorship checks.
- CX-OIC-003 Opportunity to CPQ Quote: qualified opportunity to CPQ quote draft handoff with line validation.
- CX-OIC-004 CPQ Approval and Document Generation: quote approval packet and controlled document draft.
- CX-OIC-005 Quote to ERP Order: approval-controlled ERP order draft from an approved CPQ quote.
- CX-OIC-006 Order, Shipment, Invoice Visibility: read-only ERP, SCM, and AR visibility returned to CX users.

## Build Rules

- All Wave 1 integrations run in dry-run mode until tenant-specific OIC endpoints and credentials are configured.
- CX-OIC-005 requires approval for production order creation.
- All integrations must emit business identifiers and correlation IDs.
- All mappings use canonical payloads before target-specific REST or Fusion SaaS Adapter calls.
- Fault handling must use global fault policy, idempotency keys, and replay-safe retry controls.
