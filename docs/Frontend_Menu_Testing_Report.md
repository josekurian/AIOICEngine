# AIOICEngine Frontend Menu Testing Report

The updated frontend implements all left menu route handlers and exposes all Fusion Applications module, agent, and workflow catalogs.

Expected URL: `http://localhost:8099/`

Catalog counts:

```text
Applications: 6
Modules: 119
Agents: 119
Workflows: 119
```

Smoke checks:

```bash
curl http://localhost:8099/health
curl http://localhost:8099/api/dashboard/summary
curl http://localhost:8099/api/fusion/applications
curl http://localhost:8099/api/fusion/modules
curl http://localhost:8099/api/agents
curl http://localhost:8099/api/workflows
curl -X POST http://localhost:8099/api/testing/regression
```
