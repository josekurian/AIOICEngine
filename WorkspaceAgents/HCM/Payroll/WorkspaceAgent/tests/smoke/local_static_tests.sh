#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
./HCMWorkspaceAgentAutomation.sh check
./HCMWorkspaceAgentAutomation.sh lint-formula samples/fast_formulas/AIOIC_EXTRACT_ACTIVE_US_EMPLOYEES.ff || true
./HCMWorkspaceAgentAutomation.sh validate-extract samples/extract_specs/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.json || true
echo "Start mock server in another terminal, then run: ./HCMWorkspaceAgentAutomation.sh run-tests"
