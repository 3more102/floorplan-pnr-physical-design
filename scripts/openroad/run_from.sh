#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: ./run_from.sh <stage>

Stages:
  01_floorplan  02_power  03_place  04_cts  05_route  06_finish

This resumes the direct educational OpenROAD flow from an existing checkpoint.
It does not automatically run optional signoff-extension stages 07/08.
USAGE
}

[[ $# -eq 1 ]] || { usage; exit 2; }
start="$1"
stages=(01_floorplan 02_power 03_place 04_cts 05_route 06_finish)

start_idx=-1
for i in "${!stages[@]}"; do
  [[ "${stages[$i]}" == "$start" ]] && start_idx="$i"
done
[[ "$start_idx" -ge 0 ]] || { echo "ERROR: unknown stage '$start'" >&2; usage; exit 2; }

case "$start" in
  01_floorplan)
    [[ -f ../../netlist/pnr_demo_top_synth.v ]] || {
      echo "ERROR: synthesized netlist missing; run make synth-openroad first." >&2; exit 3; }
    ;;
  02_power) prereq=../../results/or_01_floorplan.odb ;;
  03_place) prereq=../../results/or_02_power.odb ;;
  04_cts) prereq=../../results/or_03_placed.odb ;;
  05_route) prereq=../../results/or_04_cts.odb ;;
  06_finish) prereq=../../results/or_05_routed.odb ;;
esac

if [[ -n "${prereq:-}" && ! -f "$prereq" ]]; then
  echo "ERROR: resume prerequisite is missing: $prereq" >&2
  exit 4
fi

mkdir -p ../../logs ../../reports ../../results
for ((i=start_idx; i<${#stages[@]}; i++)); do
  step="${stages[$i]}"
  echo "===== $step ====="
  openroad "${step}.tcl" | tee "../../logs/${step}.log"
done
