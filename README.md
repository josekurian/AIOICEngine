# AIOICEngine Starter Kit

AIOICEngine is a reference implementation plan and runnable project skeleton for experimenting with **Oracle Integration Cloud (OIC) AI Agents**, Fusion Apps integrations, payroll automation, RAG / knowledge retrieval, exception remediation, testing, release automation, and governed human-in-the-loop workflows.

This starter kit is designed to be copied into:

```bash
/Users/josekurian/AIOICEngine
```

## Quick start

```bash
unzip AIOICEngine_StarterKit.zip
cd AIOICEngine_StarterKit
cp .env.sample .env
vi .env
./bootstrap_local_project.sh
```

Then run:

```bash
cd /Users/josekurian/AIOICEngine
./OICAutomation.sh check
./OICAutomation.sh mock-server
./tests/smoke/test_all_capabilities.sh
```

For a real OIC instance, update `.env` with your OIC host, auth details, project/package names, and runtime endpoint. Keep `EXECUTION_MODE=DRY_RUN` until the REST wrapper integration and tools are validated.

## What this kit includes

- Implementation plan and architecture docs
- Directory structure for `/Users/josekurian/AIOICEngine`
- Single external endpoint pattern: `POST /agent/aioic/run`
- Payroll AI automation payloads and prompt templates
- OIC fault remediation and autonomous recovery workflows
- RAG and OpenSearch query examples
- Knowledge graph schema starter
- Agent definitions and governance policies
- Postman collection and OpenAPI spec
- Shell automation and smoke tests
- Local mock server for dry-run tests

## Optimization and tuning requirement

AIOICEngine must continuously add and tune AI Agents, AI Workflows, required Sub-Agents, and AI assistants for every new module, process, exception pattern, integration, approval path, and operational control. Use the optimization and tuning documentation in `docs/optimization_and_tuning/` before changing agents, workflows, prompts, RAG sources, OIC integrations, frontend API tests, or production readiness controls.

## Safety defaults

The kit defaults to `DRY_RUN` and `ANALYZE_ONLY` mode. Write-risk actions such as payroll flow submission, element entry creation, data migration execution, and auto-remediation must be explicitly enabled.


## HCM Extension

This package includes the AIOICEngine HCM extension under `HCM/`. It adds subdirectories and implementation plans for Core HR, Workforce Structures, Workforce Lifecycle, Absence, Payroll, Benefits, Compensation, Talent, Recruiting, Learning, Time and Labor, Workforce Health and Safety, Employee Experience, HR Help Desk, Security, and Reporting/Analytics.

Quick start:

```bash
cd /Users/josekurian/AIOICEngine
./HCM/HCMAutomation.sh check
./HCM/HCMAutomation.sh mock-server
```

In another terminal:

```bash
cd /Users/josekurian/AIOICEngine
./HCM/tests/smoke/test_all_hcm_modules.sh
```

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
