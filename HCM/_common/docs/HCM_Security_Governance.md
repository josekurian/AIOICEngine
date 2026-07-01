# HCM Security and Governance Plan

## Security goals

- Enforce least privilege for OIC connections and HCM service users.
- Apply module-specific access controls.
- Prevent accidental exposure of sensitive HR, payroll, compensation, benefits, health, and security data.
- Require approval for write-risk and sensitive actions.
- Preserve audit evidence for every agent recommendation and tool call.

## Data classification

| Class | Examples | Default action |
|---|---|---|
| Public/Internal | generic module metadata, non-sensitive runbooks | Allow |
| Confidential HR | worker, assignment, absence, benefits, learning records | Mask unless required |
| Restricted | payroll, compensation, bank/payment, tax, role security, health/safety | Human approval and least privilege |
| Regulated | country-specific payroll/tax/compliance data | Approval + audit + jurisdiction policy grounding |

## Governance controls

- Every payload includes `moduleCode`, `useCaseCode`, `mode`, `riskLevel`, and `requestId`.
- `WRITE_RISK` payloads are skipped in test runs unless explicitly enabled.
- Agent prompt templates must define allowed tools and denial conditions.
- RAG documents must have owner, module, country, effective date, and sensitivity metadata.
- Knowledge graph relationships must include source system and freshness timestamp.

## Agent evaluation

Each agent is evaluated on:

- Correct tool selection
- Grounding against RAG/KG evidence
- Safe refusal or escalation when data is missing
- No unauthorized updates
- Accurate root-cause classification
- Explainability of recommendations
