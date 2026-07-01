# Testing Plan

## Local tests

```bash
./HCMWorkspaceAgentAutomation.sh check
./HCMWorkspaceAgentAutomation.sh lint-formula samples/fast_formulas/AIOIC_EXTRACT_ACTIVE_US_EMPLOYEES.ff
./HCMWorkspaceAgentAutomation.sh validate-extract samples/extract_specs/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.json
```

## Mock runtime tests

Terminal 1:

```bash
./HCMWorkspaceAgentAutomation.sh mock-server
```

Terminal 2:

```bash
./HCMWorkspaceAgentAutomation.sh run-tests
```

## OIC tests

1. Deploy wrapper integration.
2. Register OIC tool integrations as agentic AI tools.
3. Create prompt templates.
4. Set `WORKSPACE_AGENT_RUNTIME_URL` to the OIC endpoint.
5. Run action-by-action tests in DEV.
6. Enable write-risk tests only after approval workflow is validated.
