# Primavera P6 Integration

This module adds AIOICEngine support for Oracle Fusion ERP project controls integration with Oracle Primavera P6 EPPM and Oracle Primavera Cloud.

## Integration Scope

- ERP Projects, Project Costing, Project Procurement, Project Billing, budgets, commitments, actual costs, forecasts, and project tasks.
- P6 projects, WBS, activities, milestones, calendars, resources, baselines, and earned value measures.
- OIC orchestration using Fusion SaaS Adapter, REST wrappers, P6 EPPM REST, Primavera Cloud REST, BIP extracts, FBDI imports, file exchange, retries, and approval gates.

## Supported Automation

- Discover ERP and P6 project metadata.
- Validate ERP task to P6 WBS/activity mappings.
- Analyze critical path drift, baseline staleness, schedule health, earned value gaps, and cost variance.
- Generate approval-ready draft sync actions for ERP-to-P6 and P6-to-ERP updates.
- Produce executive schedule-risk and cost-risk summaries.

## Oracle References

- Oracle Primavera P6 EPPM REST API documents REST access to P6 EPPM functionality.
- Oracle Primavera Cloud REST API documents REST access to Primavera Cloud functionality.
- Oracle Fusion Cloud Financials and common Fusion Applications REST APIs document REST access to Fusion ERP and shared application data.
- Oracle Integration 3 Developer API documents REST management of Oracle Integration resources.

Write-back operations must remain governed by role checks, approvals, audit logging, and rollback evidence.
