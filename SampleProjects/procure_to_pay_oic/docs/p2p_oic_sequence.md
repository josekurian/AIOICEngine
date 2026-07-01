# P2P OIC Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Requester
    participant OIC as Oracle Integration Cloud
    participant Procurement as Fusion Procurement
    participant Supplier
    participant Receiving as Fusion Receiving
    participant AP as Fusion Payables
    participant Bank
    participant GL as Fusion General Ledger

    Requester->>OIC: Submit requisition
    OIC->>Procurement: Validate PR and route approval
    Procurement-->>OIC: Approved requisition
    OIC->>Procurement: Create purchase order
    OIC->>Supplier: Dispatch PO as JSON, cXML, or EDI 850
    Supplier-->>OIC: Acknowledge PO as JSON, cXML, or EDI 855
    Receiving-->>OIC: Record goods or service receipt
    Supplier-->>OIC: Submit supplier invoice
    OIC->>AP: Validate 2-way or 3-way match
    AP-->>OIC: Approved invoice or hold reason
    OIC->>Bank: Send payment instruction
    Bank-->>OIC: Return bank batch reference
    OIC->>GL: Post subledger and payment accounting
    GL-->>OIC: Accounting closed
```

## Fault path

When supplier, quantity, price, receipt, or invoice amount matching fails, the runner stops at `INVOICE_VALIDATION`, returns `P2P_FAILED`, and can write the failed message to `runtime/error_table.jsonl` when `--write-runtime` is used. This mirrors the global fault handler and failed-message table pattern used in production OIC implementations.
