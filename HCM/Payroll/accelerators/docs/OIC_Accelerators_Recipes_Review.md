
# OIC Accelerators and Recipes Review

## Summary of the reviewed K21Academy page

The reviewed page explains that Oracle Integration accelerators and recipes are pre-assembled solutions on the OIC home page that help users jump-start integrations. It distinguishes accelerators from recipes:

- Accelerators are configurable and extendable technical or business patterns. Business accelerators usually cover end-to-end processes, while technical accelerators solve common reusable problems such as failure alerts.
- Recipes are starter templates or samples intended to be extended in Oracle Integration Designer.
- Installed packages include dependent resources such as integrations, connections, certificates, lookups, and libraries.
- After install, the normal operational flow is configure dependent resources, activate integrations, and test/run.
- Resource configuration usually includes editing or replacing connections/certificates, updating integration properties, and adding schedules for scheduled orchestration integrations.

## How this applies to HCM Payroll

For AIOICEngine, we treat a payroll recipe as a reusable starter package and a payroll accelerator as a larger business or technical solution package. The automation scripts in this kit focus on the parts that are safe and practical to automate:

1. Scaffold recipe/accelerator metadata.
2. Import OIC `.par` packages when available.
3. Configure package resource manifests and report what must be updated.
4. Activate listed integrations using the OIC Developer API.
5. Runtime-test OIC AI Agent wrapper endpoints.
6. Run smoke tests and generate reports.

## What remains manual or environment-specific

- Selecting Oracle-provided recipes from the OIC catalog is primarily a UI-driven catalog installation activity.
- Actual OIC package artifacts (`.par`) must be exported from a designed OIC project or obtained from a sanctioned source.
- Connection credential configuration must follow enterprise security policy.
- Write-risk payroll automation must require human approval.
