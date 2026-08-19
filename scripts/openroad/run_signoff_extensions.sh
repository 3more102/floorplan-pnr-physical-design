#!/usr/bin/env bash
set -euo pipefail
mkdir -p ../../logs ../../reports ../../results

if [[ ! -f ../../results/or_05_routed.odb ]]; then
  echo "ERROR: ../../results/or_05_routed.odb is missing. Run make pnr-openroad first." >&2
  exit 2
fi

for step in 07_physical_finish 08_extract_ir; do
  echo "===== $step ====="
  openroad "${step}.tcl" | tee "../../logs/${step}.log"
done
