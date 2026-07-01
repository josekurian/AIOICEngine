#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
python3 "$ROOT_DIR/scripts/validate_config.py" "$ROOT_DIR"
bash -n "$ROOT_DIR/HCMIntegrationFactory.sh"
python3 "$ROOT_DIR/scripts/create_project_scaffold.py" "$ROOT_DIR"
python3 "$ROOT_DIR/scripts/package_blueprints.py" "$ROOT_DIR"
python3 "$ROOT_DIR/scripts/generate_postman.py" "$ROOT_DIR"
python3 "$ROOT_DIR/scripts/run_e2e_mock.py" "$ROOT_DIR" > "$ROOT_DIR/reports/test_e2e_stdout.json"
echo "All smoke tests passed"
