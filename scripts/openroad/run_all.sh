#!/usr/bin/env bash
set -euo pipefail
mkdir -p ../../logs ../../reports ../../results
for step in 01_floorplan 02_power 03_place 04_cts 05_route 06_finish; do
  echo "===== $step ====="
  openroad "${step}.tcl" | tee "../../logs/${step}.log"
done
