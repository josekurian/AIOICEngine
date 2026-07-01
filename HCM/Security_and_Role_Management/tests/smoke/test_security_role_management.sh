#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
export EXECUTION_MODE="${EXECUTION_MODE:-MOCK}"
"${PROJECT_DIR}/HCM/HCMAutomation.sh" run-module SECURITY_ROLE_MANAGEMENT
