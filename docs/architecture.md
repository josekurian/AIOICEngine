# AIOICEngine Architecture

## Logical layers

```text
+----------------------------------------------------------------------------------+
| Callers                                                                          |
| Postman | Scripts | Schedulers | OCI GenAI Agents | External Agents | Apps       |
+------------------------------------------+---------------------------------------+
                                           |
                                           v
+----------------------------------------------------------------------------------+
| OIC REST Wrapper: /agent/aioic/run                                               |
| Auth | Correlation | Request Normalization | Guardrail Check | Response Envelope |
+------------------------------------------+---------------------------------------+
                                           |
                                           v
+----------------------------------------------------------------------------------+
| OIC AI Automation Engine                                                          |
| Mapping | Validation | Reconciliation | Compliance | Monitoring | Exception      |
| Audit | Migration | Release | Testing | Governance | Executive Copilot           |
+------------------------------------------+---------------------------------------+
                                           |
                          +----------------+----------------+
                          |                                 |
                          v                                 v
+------------------------------------------------+    +--------------------------------+
| OIC Integrations as Tools                      |    | Knowledge Graph + RAG          |
| Fusion HCM | ERP | EPM | SCM | REST | SOAP     |    | Metadata | Runbooks | Faults   |
| HDL | HCM Extract | Object Storage | Email      |    | Policies | Mappings | Tests    |
+------------------------------------------------+    +--------------------------------+
```

## Deployment options

1. **Single-agent pilot**: one AIOICEngine agent with all tools registered.
2. **Multi-agent production**: specialized agents coordinated by a router/collaboration agent.
3. **Hybrid MCP mode**: external agents discover OIC integrations as tools through OIC project MCP capabilities.
4. **RAG-only pilot**: no write actions; use engine for diagnostics, summaries, and recommendations.

## Recommended first environment

- OIC non-production instance
- Fusion Apps test pod
- Read-only connections first
- Local mock server for test automation
- Knowledge base with sample payroll policies and synthetic fault history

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
