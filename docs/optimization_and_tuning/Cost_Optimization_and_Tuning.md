# Cost Optimization and Tuning

## Scope

Cost tuning applies to model usage, tokens, retrieval, embeddings, OIC execution, API calls, storage, logs, observability, tests, and environment usage.

## Required tuning areas

- Model selection by task risk and complexity.
- Prompt length and context packing.
- Retrieval result count and chunk size.
- Embedding refresh schedule.
- Tool call count and retry volume.
- OIC scheduled run frequency.
- Log retention and trace sampling.
- Test environment utilization.

## Tuning checklist

1. Use smaller or faster models for classification, extraction, routing, and formatting when quality is sufficient.
2. Reserve stronger reasoning models for remediation planning, security-sensitive reviews, and complex exception analysis.
3. Trim prompt templates to required instructions and output schemas.
4. Retrieve only the context needed for the current task.
5. Deduplicate repeated workflow calls.
6. Track cost per workflow, agent, module, environment, and release.
7. Review high-cost workflows weekly and tune the worst offenders first.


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
