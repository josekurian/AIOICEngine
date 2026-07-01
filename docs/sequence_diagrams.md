# AIOICEngine Sequence Diagrams

## Payroll AI Automation

```mermaid
flowchart TD
    A[Payroll Event] --> B[OIC Scheduled Integration]
    B --> C[Validation Agent]
    B --> D[Reconciliation Agent]
    B --> E[Compliance Agent]
    B --> F[Audit Agent]
    B --> G[ERP Posting]
    B --> H[Monitoring Agent]
    H --> I[Executive Summary Generated]
```

## OIC Fault Remediation

```mermaid
flowchart TD
    A[Integration Failure] --> B[Monitoring Agent]
    B --> C[Exception Agent]
    C --> D[Knowledge Graph Search]
    D --> E[Recommended Fix]
    E --> F{Risk?}
    F -->|Low Risk Known Pattern| G[Auto Remediation]
    F -->|High Risk or Uncertain| H[Human Approval]
    G --> I[Reprocess Integration]
    H --> I[Reprocess Integration]
```

## Metadata Ingestion and Knowledge Graph Population

```mermaid
flowchart TD
    A[OIC Developer API] --> B[Discovery Workflow]
    C[Fusion Metadata APIs] --> B
    D[Exported Packages and Lookups] --> B
    B --> E[Metadata Normalization]
    E --> F[Knowledge Graph Population]
    E --> G[Vector/RAG Indexing]
    F --> H[Impact Analysis]
    G --> I[Knowledge Retrieval]
```

## Human-in-the-loop Approval

```mermaid
flowchart TD
    A[Agent Recommendation] --> B{Write-risk action?}
    B -->|No| C[Execute or Return Recommendation]
    B -->|Yes| D[Create Approval Request]
    D --> E[Approver Reviews Evidence]
    E -->|Approve| F[Execute Tool]
    E -->|Reject| G[Stop and Log Decision]
    F --> H[Audit Record]
    G --> H
```
