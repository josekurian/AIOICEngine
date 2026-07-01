# Procure-to-Pay with OIC Sample Project

This sample implements a practical procure-to-pay (P2P) flow orchestrated by Oracle Integration Cloud patterns and AIOICEngine agents. It is designed for local dry-run execution, but the integration contracts map directly to real Oracle Fusion, supplier, banking, and GL touchpoints.

## Included flow

1. Requisition creation with item, quantity, cost center, requester, supplier, and charge account data.
2. Approval workflow using hierarchy and amount-based rules.
3. Purchase order creation in ERP from the approved requisition.
4. Supplier acknowledgment through OIC with JSON, cXML, or EDI-style transformation support.
5. Goods or service receipt recording.
6. Invoice validation with 2-way and 3-way matching.
7. Payment processing with bank payment file/message handoff.
8. Accounting closure with AP, cash, expense, and accrual GL entries.

## Project layout

| Path | Purpose |
| --- | --- |
| `config/p2p_flow_config.json` | Approval rules, matching tolerances, endpoints, error handling, and observability controls. |
| `integrations/oic_integration_manifest.json` | OIC integration contracts for ERP, supplier, bank, and GL steps. |
| `mappings/canonical_p2p_schema.json` | Canonical objects and transformations across requisition, PO, receipt, invoice, payment, and accounting. |
| `payloads/requisition_to_payment_success.json` | End-to-end success scenario payload. |
| `payloads/invoice_three_way_match_fault.json` | Fault scenario that fails invoice 3-way matching and demonstrates error capture. |
| `docs/p2p_oic_sequence.md` | Sequence diagram for OIC, Fusion, supplier, bank, and GL handoffs. |
| `scripts/run_p2p_flow.py` | Local executable mock orchestrator for the complete P2P lifecycle. |
| `tests/test_p2p_flow.py` | Smoke test for the success scenario and a mismatch fault scenario. |

## Run the sample

```bash
python3 SampleProjects/procure_to_pay_oic/scripts/run_p2p_flow.py \
  --request SampleProjects/procure_to_pay_oic/payloads/requisition_to_payment_success.json
```

To write local audit and error records under `runtime/`:

```bash
python3 SampleProjects/procure_to_pay_oic/scripts/run_p2p_flow.py \
  --request SampleProjects/procure_to_pay_oic/payloads/requisition_to_payment_success.json \
  --write-runtime
```

Run validation:

```bash
python3 SampleProjects/procure_to_pay_oic/tests/test_p2p_flow.py
```

Run the fault scenario:

```bash
python3 SampleProjects/procure_to_pay_oic/scripts/run_p2p_flow.py \
  --request SampleProjects/procure_to_pay_oic/payloads/invoice_three_way_match_fault.json \
  --write-runtime
```

## OIC role in this sample

- Integration layer: routes data between Oracle Fusion Procurement, Fusion AP, supplier systems, bank systems, and GL.
- Data transformation: normalizes JSON input into canonical objects and supplier/bank-specific payloads.
- Communication handling: dispatches purchase orders, receives supplier acknowledgments and invoices, and sends payment instructions.
- Error handling: captures failed messages with correlation id, failing step, payload snapshot, and retry recommendation.
- Monitoring and tracking: emits audit events for each step with business identifiers and SLA metadata.

All external calls are mocked locally, so no Fusion, supplier, or bank credentials are required.
