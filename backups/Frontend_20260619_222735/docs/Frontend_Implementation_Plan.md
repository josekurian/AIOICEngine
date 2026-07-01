# AIOICEngine Frontend Implementation Plan

## Objective

Create a browser-based console to test AIOICEngine APIs for Oracle HCM, Payroll, Benefits, OIC recipes, Workspace Agents, Fast Formulas, HCM Extracts, BIP Reports, inbound/outbound integrations, RAG, memory, rules, observability, and approvals.

## Frontend Features

- Left-side menu for AI engines, HCM modules, Payroll Workspace pages, and Operations.
- HCM module pages with sub-menus and tabs for overview, APIs, recipes, testing, and governance.
- API Test Console with editable JSON request payloads.
- API docs page generated from the local API catalog.
- Mock server that supports all cataloged endpoint paths.
- Postman collection and OpenAPI document for external testing.

## Target Local Directory

```bash
/Users/josekurian/AIOICEngine/Frontend
```

## Recommended Runtime Pattern

```text
Frontend → API Gateway / Backend Proxy → OIC REST Wrapper → OIC AI Agent + Tools → Fusion HCM / SFTP / REST / BIP / UCM
```

## Security Notes

- Do not put OIC client secrets in browser code.
- Use an API Gateway or backend proxy for OAuth handling.
- Use non-production HCM and OIC environments first.
- Mask employee, payroll, tax, and benefits data in UI responses.
- Require human approval for high-risk write operations.
