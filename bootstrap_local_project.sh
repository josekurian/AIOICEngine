#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="/Users/josekurian/AIOICEngine"
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p "$TARGET_DIR"

# Copy the project skeleton but avoid copying generated zip artifacts back into the target.
rsync -av --exclude='*.zip' --exclude='.git' "$SOURCE_DIR/" "$TARGET_DIR/"

chmod +x "$TARGET_DIR/OICAutomation.sh" || true
find "$TARGET_DIR/scripts" -type f -name "*.sh" -exec chmod +x {} \; || true
find "$TARGET_DIR/tests" -type f -name "*.sh" -exec chmod +x {} \; || true
find "$TARGET_DIR/HCM" -type f -name "*.sh" -exec chmod +x {} \; || true

cat <<EOF
AIOICEngine project created at:
  $TARGET_DIR

Next steps:
  cd $TARGET_DIR
  cp .env.sample .env
  vi .env
  ./OICAutomation.sh check
  ./OICAutomation.sh mock-server
  ./tests/smoke/test_all_capabilities.sh
  ./HCM/HCMAutomation.sh check
  ./HCM/tests/smoke/test_all_hcm_modules.sh
EOF
