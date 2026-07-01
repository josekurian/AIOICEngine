# Implementation Plan: HCM Extract, Fast Formula, BIP, Payroll and Benefits OIC Integration Factory

## Objective
Create reusable AIOICEngine integration projects and package blueprints for Oracle HCM Payroll and Benefits inbound and outbound integration patterns.

## Source-aligned patterns
- HCM Extract bulk data: create and schedule the extract in Fusion HCM, deliver to WebCenter Content, populate the extract Integration Name, configure OIC HCM Adapter Receive Files / Extract Bulk Data, map `lastProcessedDocumentId`, read the returned file reference in Stage File segments, then update the processed document id.
- HCM Extract + Fast Formula + BIP: use HCM Extract for structured data groups and records, Fast Formula for row-level derived values, and BI Publisher templates/style sheets for summaries, counts, averages, headers/trailers and file layout.
- Inbound HDL: REST trigger or scheduled file pickup, validate with AI, require approval for risky updates, generate HDL, upload/import/load, monitor and reconcile.

## Target projects
1. AIOIC HCM Payroll Outbound Integrations
2. AIOIC HCM Payroll Inbound Integrations
3. AIOIC HCM Benefits Outbound Integrations
4. AIOIC HCM Benefits Inbound Integrations
5. AIOIC HCM AI Automation and Workspace Agents

## Deliverables
- Project blueprints
- Package blueprints
- Integration catalog
- OIC tool manifest
- Prompt templates
- RAG query catalog
- Security/approval policy
- Sample HCM Extract XML
- Sample Fast Formula
- Sample BIP SQL and layout placeholder
- Postman collection
- Mock E2E test
- Smoke tests
