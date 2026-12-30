#!/usr/bin/env bash
# Builds the Agensi upload: agent-pricing-teardown.zip next to this script.
# Run from anywhere: bash listings/agensi/build-zip.sh
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="$here/agent-pricing-teardown.zip"
rm -f "$out"
cd "$here"
zip -r -X "$out" agent-pricing-teardown \
  -x '*.DS_Store' -x '__MACOSX/*' -x '*/._*'
unzip -l "$out"
