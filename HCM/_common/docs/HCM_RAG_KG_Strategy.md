# HCM RAG and Knowledge Graph Strategy

## RAG content types

- Functional design documents
- Technical design documents
- Configuration workbooks
- HCM security matrix
- Payroll calendars and cutoffs
- Absence policies
- Benefits program guides
- Compensation cycle rules
- Recruiting operating procedures
- Learning compliance catalogs
- HR Help Desk knowledge articles
- OIC mapping specifications
- OIC fault remediation runbooks
- HCM Extract and HDL documentation

## Retrieval patterns

### Semantic search

```json
{
  "SemanticSearchQuery": "What validation checks are required before processing this HCM transaction?",
  "TextSearchQuery": "",
  "maxResults": 5,
  "augmentResponseWithSurroundingTextChunksCount": 2
}
```

### Hybrid search

```json
{
  "SemanticSearchQuery": "policy requirements for termination, final pay, benefits, access removal, and offboarding",
  "TextSearchQuery": "termination final pay offboarding access removal",
  "maxResults": 8,
  "augmentResponseWithSurroundingTextChunksCount": 2
}
```

## Knowledge graph node types

```cypher
(:Worker)-[:HAS_ASSIGNMENT]->(:Assignment)
(:Assignment)-[:IN_POSITION]->(:Position)
(:Position)-[:BELONGS_TO_DEPARTMENT]->(:Department)
(:Worker)-[:HAS_PAYROLL_RELATIONSHIP]->(:PayrollRelationship)
(:Worker)-[:HAS_BENEFIT_ENROLLMENT]->(:BenefitEnrollment)
(:Worker)-[:HAS_ABSENCE]->(:Absence)
(:Worker)-[:HAS_TIME_CARD]->(:TimeCard)
(:Integration)-[:USES_OBJECT]->(:HCMObject)
(:Fault)-[:OCCURRED_IN]->(:Integration)
(:PolicyDocument)-[:GOVERNS]->(:UseCase)
(:Agent)-[:CAN_CALL]->(:Tool)
(:Approval)-[:AUTHORIZES]->(:Action)
```

## Freshness rules

- Policies require effective start and end dates.
- Integration metadata requires environment and version.
- Payroll and benefits rules require country/LDG context.
- Security data requires last review timestamp.
