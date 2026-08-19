#!/usr/bin/env bash
set -euo pipefail
mkdir -p ../../logs ../../reports ../../results
openroad 09_debug_reports.tcl | tee ../../logs/09_debug_reports.log
python3 ../../tools/timing_triage.py
python3 ../../tools/cts_summary.py
