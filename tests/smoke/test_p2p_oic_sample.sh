#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
PYTHONDONTWRITEBYTECODE=1 python3 "$PROJECT_DIR/SampleProjects/procure_to_pay_oic/tests/test_p2p_flow.py"
