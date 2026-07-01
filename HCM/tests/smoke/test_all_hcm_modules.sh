#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
source "${PROJECT_DIR}/.env" 2>/dev/null || true

export EXECUTION_MODE="${EXECUTION_MODE:-MOCK}"
export RUN_WRITE_RISK_TESTS="${RUN_WRITE_RISK_TESTS:-false}"

"${PROJECT_DIR}/HCM/HCMAutomation.sh" check
"${PROJECT_DIR}/HCM/HCMAutomation.sh" run-all-modules
