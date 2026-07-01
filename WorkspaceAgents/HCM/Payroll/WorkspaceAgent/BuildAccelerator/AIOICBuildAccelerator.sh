#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${ROOT_DIR}/.env.build"
if [[ -f "$ENV_FILE" ]]; then
  set -a
  # shellcheck source=/dev/null
  source "$ENV_FILE"
  set +a
fi
: "${AIOIC_RUN_MODE:=MOCK}"
: "${TRACE_ID_PREFIX:=AIOIC-HCM-PAYROLL-BUILD}"
: "${ALLOW_EXTRACT_SUBMIT:=false}"
: "${ALLOW_TARGET_DELIVERY:=false}"

log(){ printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"; }
usage(){ cat <<'EOUSAGE'
AIOICBuildAccelerator.sh commands:
  check                         Validate local dependencies, JSON, schemas, and sample files
  init                          Create required local folders
  show-config                   Print non-secret configuration summary
  harvest-metadata              Harvest or mock Fusion HCM metadata catalogs
  build-dbi-catalog             Build Fast Formula DBI/context catalog from harvested metadata
  package-formula <spec.json>   Generate HDL ZIP package for a Fast Formula spec
  package-sample-formulas       Generate HDL packages for bundled sample formula specs
  validate-extract-xml <file>   Validate local HCM Extract XML structure
  package-extract-xml <file>    Package Extract XML for controlled manual import
  generate-oic-tools-manifest   Generate OIC tool interface manifest from contracts
  generate-postman              Generate Postman collection for all build accelerator tools
  submit-extract                Call/mock OIC Submit Extract tool
  monitor-extract               Call/mock OIC Monitor Extract tool
  download-output               Call/mock OIC Download Extract Output tool
  transform-output              Transform sample extract output to target format
  deliver-output                Deliver/mock target delivery
  reconcile-output              Reconcile source/extract/target counts
  retry-failed                  Retry/mock failed extract run
  run-e2e-mock                  Run full mocked submit-monitor-download-transform-deliver-reconcile flow
  run-tests                     Run smoke tests
EOUSAGE
}

run_py(){ python3 "$ROOT_DIR/scripts/$1" "${@:2}"; }

case "${1:-}" in
  check)
    log "Checking Build Accelerator in $ROOT_DIR"
    command -v python3 >/dev/null || { echo "python3 is required"; exit 1; }
    python3 - <<'INNERCHECK'
from pathlib import Path
import json, sys
root=Path.cwd()
errors=[]
for p in root.rglob('*.json'):
    try: json.loads(p.read_text())
    except Exception as e: errors.append(f'{p}: {e}')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('JSON validation OK')
INNERCHECK
    bash "$ROOT_DIR/tests/smoke/local_build_tests.sh"
    ;;
  init)
    mkdir -p "$ROOT_DIR"/{metadata/raw,metadata/harvested,metadata/catalogs,packages/hdl,packages/extract_xml,output/extracts,output/transformed,output/delivery,output/reconciliation,logs,reports}
    log "Initialized folders"
    ;;
  show-config)
    cat <<EOFCONF
AIOIC_RUN_MODE=${AIOIC_RUN_MODE}
FUSION_HCM_HOST=${FUSION_HCM_HOST:-}
OIC_HOST=${OIC_HOST:-}
EXTRACT_NAME=${EXTRACT_NAME:-}
EXTRACT_DELIVERY_TYPE=${EXTRACT_DELIVERY_TYPE:-}
ALLOW_EXTRACT_SUBMIT=${ALLOW_EXTRACT_SUBMIT}
ALLOW_TARGET_DELIVERY=${ALLOW_TARGET_DELIVERY}
EOFCONF
    ;;
  harvest-metadata)
    run_py metadata_harvester.py --root "$ROOT_DIR" --mode "$AIOIC_RUN_MODE"
    ;;
  build-dbi-catalog)
    run_py dbi_catalog_builder.py --root "$ROOT_DIR"
    ;;
  package-formula)
    [[ $# -ge 2 ]] || { echo "Usage: $0 package-formula <spec.json>"; exit 1; }
    run_py hdl_formula_packager.py --root "$ROOT_DIR" --spec "$2"
    ;;
  package-sample-formulas)
    for spec in "$ROOT_DIR"/samples/formula_specs/*.json; do
      run_py hdl_formula_packager.py --root "$ROOT_DIR" --spec "$spec"
    done
    ;;
  validate-extract-xml)
    [[ $# -ge 2 ]] || { echo "Usage: $0 validate-extract-xml <file.xml>"; exit 1; }
    run_py extract_xml_manager.py --root "$ROOT_DIR" validate --file "$2"
    ;;
  package-extract-xml)
    [[ $# -ge 2 ]] || { echo "Usage: $0 package-extract-xml <file.xml>"; exit 1; }
    run_py extract_xml_manager.py --root "$ROOT_DIR" package --file "$2"
    ;;
  generate-oic-tools-manifest)
    run_py generate_oic_tools_manifest.py --root "$ROOT_DIR"
    ;;
  generate-postman)
    run_py generate_postman.py --root "$ROOT_DIR"
    ;;
  submit-extract)
    [[ "$ALLOW_EXTRACT_SUBMIT" == "true" || "$AIOIC_RUN_MODE" != "LIVE" ]] || { echo "Set ALLOW_EXTRACT_SUBMIT=true for LIVE submit."; exit 2; }
    run_py oic_extract_tool_runner.py --root "$ROOT_DIR" --tool submit
    ;;
  monitor-extract)
    run_py oic_extract_tool_runner.py --root "$ROOT_DIR" --tool monitor
    ;;
  download-output)
    run_py oic_extract_tool_runner.py --root "$ROOT_DIR" --tool download
    ;;
  transform-output)
    run_py transform_extract_output.py --root "$ROOT_DIR"
    ;;
  deliver-output)
    [[ "$ALLOW_TARGET_DELIVERY" == "true" || "$AIOIC_RUN_MODE" != "LIVE" ]] || { echo "Set ALLOW_TARGET_DELIVERY=true for LIVE delivery."; exit 2; }
    run_py oic_extract_tool_runner.py --root "$ROOT_DIR" --tool deliver
    ;;
  reconcile-output)
    run_py reconcile_extract_output.py --root "$ROOT_DIR"
    ;;
  retry-failed)
    run_py oic_extract_tool_runner.py --root "$ROOT_DIR" --tool retry
    ;;
  run-e2e-mock)
    export AIOIC_RUN_MODE=MOCK
    run_py run_e2e_mock.py --root "$ROOT_DIR"
    ;;
  run-tests)
    bash "$ROOT_DIR/tests/smoke/local_build_tests.sh"
    ;;
  *) usage; exit 1 ;;
esac
