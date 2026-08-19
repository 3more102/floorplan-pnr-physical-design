#!/usr/bin/env bash
# Re-run the OpenROAD flow at several floorplan utilizations.
# Each run is isolated under experiments/run_<util>/.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

for UTIL in 50 55 60 65 70; do
  RUN="$ROOT/experiments/run_${UTIL}"
  rm -rf "$RUN"
  mkdir -p "$RUN"
  cp -r "$ROOT/config" "$ROOT/constraints" "$ROOT/netlist" "$ROOT/reports" "$ROOT/results" "$ROOT/logs" "$RUN/"
  cp -r "$ROOT/scripts" "$RUN/"
  sed -i "s/set CORE_UTILIZATION 60/set CORE_UTILIZATION ${UTIL}/" "$RUN/config/openroad_setup.tcl"
  echo "=== Utilization ${UTIL}% ==="
  (cd "$RUN/scripts/openroad" && ./run_all.sh)
done

echo "Sweep complete. Compare WNS/TNS, route status and DRC reports under experiments/run_*/reports/."
