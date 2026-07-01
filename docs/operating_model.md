# Operating Model

## Roles

- OIC Automation Owner
- Payroll Process Owner
- Integration Architect
- Security Approver
- Release Manager
- AI Governance Reviewer
- Operations Support Analyst

## Daily operations

1. Scheduled payroll control workflow runs each morning.
2. Monitoring agent reviews OIC faults and flow health.
3. Exception agent groups failures by root cause.
4. Executive copilot creates summary for leadership.
5. Human approvers review write-risk recommendations.
6. Optimization agent reviews whether new AI Agents, AI Workflows, required Sub-Agents, or AI assistants are needed for new exceptions, modules, controls, or recurring manual work.

## Weekly operations

1. Review agent evaluation results.
2. Review new fault patterns and update runbooks.
3. Review prompt template drift.
4. Refresh knowledge base and graph metadata.
5. Apply the optimization and tuning documentation in `docs/optimization_and_tuning/` to prioritize agent, workflow, prompt, RAG, OIC, security, observability, performance, cost, frontend, and testing improvements.

## Release operations

1. Export package from source OIC environment.
2. Run test workflow.
3. Generate migration plan.
4. Migrate configuration and security mappings.
5. Activate integrations.
6. Run smoke tests.
7. Publish release summary.
8. Confirm every release item has the required AI Agent, AI Workflow, Sub-Agent, AI assistant, test, approval, and observability updates.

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
