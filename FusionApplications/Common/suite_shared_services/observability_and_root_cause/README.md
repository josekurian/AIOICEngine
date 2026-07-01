# Observability and Root Cause — Common / Suite Shared Services

**Agent:** `Common_OBSERVABILITY_AND_ROOT_CAUSE_AGENT`  
**Endpoint:** `/agent/fusion/common/observability_and_root_cause/run`  
**Status:** PLANNED_SCAFFOLDED

## Purpose
Extend AIOICEngine automation to the Oracle Fusion **Observability and Root Cause** module using the standard module automation pattern.

## Baseline Capabilities
- Discovery and module metadata ingestion
- Business object and REST/SOAP adapter mapping
- OIC project and integration blueprint generation
- AI agent manifest and prompt template generation
- RAG knowledge-base ingestion and query templates
- Knowledge graph entity and relationship mapping
- Validation and exception triage rules
- Human-in-the-loop approval policies
- Security, RBAC, SoD, and audit controls
- Mock request/response payloads and smoke tests
- OpenAPI and Postman test collection generation
- Observability, SLA, and root-cause reporting
- Executive summary and operational dashboard
- Release checklist and migration packaging

## How to test in mock mode
```bash
./AIOICFusionApplicationsAutomation.sh run-module Common observability_and_root_cause
```
