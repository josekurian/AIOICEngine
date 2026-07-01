# Primavera P6 Integration RAG Queries

## Discovery

- What ERP Projects, Project Costing, Project Procurement, and Project Billing objects are required for ERP-to-Primavera P6 integration?
- What P6 EPPM REST or Primavera Cloud REST resources expose projects, WBS, activities, milestones, calendars, resources, baselines, and earned value data?
- Which OIC connections, integrations, lookups, schedules, and certificates support the ERP/P6 integration flow?

## Mapping

- How should ERP project number, task number, expenditure organization, resource, CBS, budget, commitment, actual cost, and forecast fields map to P6 project, WBS, activity, resource, baseline, and earned value fields?
- Which mappings are missing, stale, many-to-one, or inconsistent across ERP and P6?
- What lookup values normalize project status, activity status, calendar, unit of measure, cost code, and resource class?

## Validation

- Which P6 activities are outside the approved ERP project date range or baseline?
- Which ERP tasks have no P6 activity mapping?
- Which P6 critical path changes affect ERP forecast finish date, budget, or revenue recognition?
- Which actual cost, commitment, or earned value variances require project control review?

## Remediation

- What OIC retry, reprocess, or mapping correction should be proposed for the failed ERP/P6 integration instance?
- Which updates require human approval before ERP or P6 write-back?
- What executive schedule-risk and cost-risk summary should be generated for the project controls owner?
