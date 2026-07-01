# Optimization and Tuning Documentation

This folder defines the AIOICEngine optimization and tuning requirements for AI Agents, AI Workflows, Sub-Agents, AI assistants, Oracle Integration Cloud automation, Fusion Applications modules, RAG, knowledge graph, security, observability, cost, and runtime quality.

## Mandatory expansion requirement

Every optimization and tuning activity must evaluate whether the project needs additional AI Agents, AI Workflows, required Sub-Agents, or AI assistants. If the change introduces a new domain, process, exception type, approval path, integration pattern, data source, reporting need, or operational control, the implementation must add or update the matching agent and workflow definitions.

## Required documentation set

- [AI Agent Optimization and Tuning](AI_Agent_Optimization_and_Tuning.md)
- [AI Workflow Optimization and Tuning](AI_Workflow_Optimization_and_Tuning.md)
- [Sub-Agent and AI Assistant Optimization](Sub_Agent_and_AI_Assistant_Optimization.md)
- [Performance Optimization and Tuning](Performance_Optimization_and_Tuning.md)
- [Cost Optimization and Tuning](Cost_Optimization_and_Tuning.md)
- [RAG and Knowledge Graph Optimization](RAG_and_Knowledge_Graph_Optimization.md)
- [Prompt and Tool Tuning](Prompt_and_Tool_Tuning.md)
- [OIC Integration Optimization and Tuning](OIC_Integration_Optimization_and_Tuning.md)
- [Security and Governance Tuning](Security_and_Governance_Tuning.md)
- [Observability and Reliability Tuning](Observability_and_Reliability_Tuning.md)
- [Data Quality and Metadata Tuning](Data_Quality_and_Metadata_Tuning.md)
- [Frontend and API Optimization](Frontend_and_API_Optimization.md)
- [Testing and Evaluation Tuning](Testing_and_Evaluation_Tuning.md)

## Usage rule

Use this documentation before adding or changing modules, workflows, prompts, RAG queries, OIC integrations, frontend API tests, runbooks, or production readiness controls. Each change should declare which optimization documents were applied and what agents, workflows, Sub-Agents, and assistants were added or updated.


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
