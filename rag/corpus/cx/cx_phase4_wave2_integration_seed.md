# Oracle CX Phase 4 Wave 2 Integration Seed

Wave 2 implements service, field service, entitlement, subscription, and digital customer service integration contracts.

## Integrations

- CX-OIC-007 Service Request Intake and Classification: creates classified service request drafts and routing evidence.
- CX-OIC-008 Knowledge Recommendation and Response Drafting: retrieves knowledge and drafts cited service responses.
- CX-OIC-009 Entitlement and Warranty Verification: validates warranty, subscription, contract, SLA, and billable routing.
- CX-OIC-010 Field Service Dispatch and Work Order Sync: prepares field activity drafts and technician context.
- CX-OIC-011 Parts Availability and Reservation: checks service parts availability and reservation readiness.
- CX-OIC-012 Subscription Activation and Renewal: prepares approval-controlled subscription lifecycle drafts.
- CX-OIC-013 Digital Customer Service Deflection: recommends self-service deflection or escalation-ready SR drafts.

## Build Rules

- All Wave 2 integrations run in dry-run mode until tenant-specific OIC endpoints and credentials are configured.
- Customer communications and subscription changes remain draft or approval-controlled.
- Entitlement overrides require human approval.
- Field dispatch and parts reservation are draft-only until operational owners approve production writes.
