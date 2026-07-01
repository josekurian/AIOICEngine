#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="$ROOT_DIR/.env.factory"
[ -f "$ENV_FILE" ] && source "$ENV_FILE"
cmd="${1:-help}"; arg="${2:-}"
require_python(){ command -v python3 >/dev/null || { echo "python3 is required"; exit 1; }; }
case "$cmd" in
  help) grep -E '^  [a-zA-Z0-9_-]+\)' "$0" | sed 's/)$/ /' ;;
  check) require_python; python3 "$ROOT_DIR/scripts/validate_config.py" "$ROOT_DIR"; bash -n "$ROOT_DIR/HCMIntegrationFactory.sh"; find "$ROOT_DIR/tests/smoke" -name "*.sh" -exec bash -n {} \;; echo "OK: validation completed" ;;
  list-projects) require_python; python3 "$ROOT_DIR/scripts/list_items.py" "$ROOT_DIR" projects ;;
  list-integrations) require_python; python3 "$ROOT_DIR/scripts/list_items.py" "$ROOT_DIR" integrations ;;
  show-integration) require_python; python3 "$ROOT_DIR/scripts/list_items.py" "$ROOT_DIR" show "$arg" ;;
  scaffold-projects) require_python; python3 "$ROOT_DIR/scripts/create_project_scaffold.py" "$ROOT_DIR" ;;
  scaffold-packages) require_python; python3 "$ROOT_DIR/scripts/package_blueprints.py" "$ROOT_DIR" ;;
  generate-postman) require_python; python3 "$ROOT_DIR/scripts/generate_postman.py" "$ROOT_DIR" ;;
  mock-server) require_python; python3 "$ROOT_DIR/mock/mock_hcm_integration_factory.py" ;;
  run-action) require_python; python3 "$ROOT_DIR/scripts/call_agent_action.py" "$ROOT_DIR" "$arg" ;;
  run-tests) bash "$ROOT_DIR/tests/smoke/test_all.sh" ;;
  run-e2e-mock) require_python; python3 "$ROOT_DIR/scripts/run_e2e_mock.py" "$ROOT_DIR" ;;
  import-oic-packages) echo "Place real exported OIC .par/.iar files in packages/oic_par. Import automation is guarded and requires OIC credentials."; find "$ROOT_DIR/packages/oic_par" \( -name "*.par" -o -name "*.iar" \) -print || true ;;
  activate-integrations) echo "Activation placeholder: requires real OIC integration IDs and versions from your environment." ;;
  *) echo "Unknown command: $cmd"; exit 1 ;;
esac
