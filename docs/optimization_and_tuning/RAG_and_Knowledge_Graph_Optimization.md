# RAG and Knowledge Graph Optimization

## Scope

RAG and knowledge graph tuning applies to module documentation, runbooks, prompt templates, OIC integration metadata, Fusion object metadata, policies, known error catalogs, evaluation cases, and operational evidence.

## Required tuning areas

- Source freshness.
- Chunking strategy.
- Metadata tagging.
- Retrieval ranking.
- Knowledge graph entity and relationship quality.
- Citation and evidence quality.
- Hallucination prevention.
- Conflicting source detection.

## Tuning checklist

1. Tag documents by module, process, object, role, environment, risk level, and source date.
2. Keep runbooks and production evidence separate from design drafts.
3. Prefer authoritative module docs, implementation plans, API specs, and approved runbooks.
4. Add known fault patterns and remediation outcomes to the knowledge graph.
5. Evaluate retrieval with expected-answer test cases.
6. Track no-hit, low-confidence, stale-source, and conflicting-source events.
7. Require citations or evidence references for operational recommendations.


## Local Ollama Cost-Control Rules

Use local Ollama first for eligible internal backend work before paid hosted models.

| Purpose | Local model |
| --- | --- |
| Extraction, code, reasoning, mapping | `phi4:14b` |
| Summarization and synthesis | `llama3.1:latest` |
| Classification and fast routing | `llama3.2:3b` |
| Embeddings and local retrieval | `nomic-embed-text` |

Required rules:

- Read model names from shared environment configuration instead of hard-coding paid model names.
- Log provider, model, task type, route reason, and fallback reason in run metadata.
- Use paid hosted models only for approved customer-facing work, hosted tools, web/file search, large-context needs, or eval-proven quality gaps.
- Do not silently fallback from local to paid models; require an approved fallback rule or return a blocked state.
