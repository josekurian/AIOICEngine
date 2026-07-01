# AIOICEngine Frontend Kit

This kit provides a browser-based frontend to test AIOICEngine APIs for Oracle HCM, Payroll, Benefits, OIC recipes, Workspace Agents, Fast Formulas, HCM Extracts, BIP Reports, inbound/outbound integrations, RAG, memory, rules, observability, and approvals.

## Install into AIOICEngine

```bash
cd ~/Downloads
unzip AIOICEngine_Frontend_Kit.zip
cd AIOICEngine_Frontend_Kit
./install_into_aioicengine.sh
```

## Run locally

```bash
cd /Users/josekurian/AIOICEngine/Frontend
./run_frontend.sh
```

Open:

```text
http://localhost:8099
```

## Smoke test

```bash
cd /Users/josekurian/AIOICEngine/Frontend
./tests/smoke_api_tests.sh
```

## Main files

```text
public/index.html                         Main frontend
public/assets/js/app.js                   SPA logic
public/assets/css/styles.css              UI styling
public/assets/data/navigation.json        Left-side menu structure
public/assets/data/api-catalog.json       API docs and request/response samples
server/mock_api_server.py                 Static frontend + mock API server
docs/API_Documentation.md                 Markdown API docs
openapi/aioicengine-frontend-api.yaml     OpenAPI reference
postman/AIOICEngine_Frontend_API_Tests.postman_collection.json
```

## Real endpoint testing

The header contains an **API Base URL** field. Keep it as `http://localhost:8099` for mock mode. Change it to your OIC/API Gateway URL for real testing.

Recommended secure production pattern:

```text
Frontend → API Gateway / Backend Proxy → OIC REST Wrapper → OIC AI Agent + Tools → Fusion HCM
```
