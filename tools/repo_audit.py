#!/usr/bin/env python3
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
checks = {
    "small RTL": ROOT/"rtl/pnr_demo_top.sv",
    "advanced top": ROOT/"rtl/advanced/backend_soc_top.sv",
    "advanced SDC": ROOT/"constraints/backend_soc_top.sdc",
    "ICC2 flow": ROOT/"scripts/icc2/run_all.tcl",
    "OpenROAD direct flow": ROOT/"scripts/openroad/run_all.sh",
    "ORFS profile": ROOT/"scripts/orfs/config.mk",
    "floorplan experiment matrix": ROOT/"experiments/floorplan_matrix.py",
    "QoR ranking tool": ROOT/"tools/qor_compare.py",
    "post-route extension": ROOT/"scripts/openroad/run_signoff_extensions.sh",
    "QoR dashboard": ROOT/"tools/build_dashboard.py",
    "run manifest": ROOT/"tools/create_run_manifest.py",
    "signoff checklist": ROOT/"docs/SIGNOFF_CHECKLIST.md",
    "checkpoint resume": ROOT/"scripts/openroad/run_from.sh",
    "closure debug reports": ROOT/"scripts/openroad/09_debug_reports.tcl",
    "timing triage": ROOT/"tools/timing_triage.py",
    "CTS summary": ROOT/"tools/cts_summary.py",
    "MMMC manifest": ROOT/"config/mmmc_scenarios.example.json",
    "low-power readiness": ROOT/"constraints/low_power.example.upf",
    "evidence bundler": ROOT/"tools/build_evidence_bundle.py",
    "multi-clock top": ROOT/"rtl/advanced/backend_soc_mc_top.sv",
    "multi-clock SDC": ROOT/"constraints/backend_soc_mc_top.sdc",
    "pin planning hook": ROOT/"scripts/openroad/00_pin_plan.tcl",
    "macro planning hook": ROOT/"scripts/openroad/10_macro_plan.tcl",
    "CTS experiment matrix": ROOT/"experiments/cts_matrix.py",
    "multi-clock ORFS profile": ROOT/"scripts/orfs/config_mc.mk",
    "timing ECO planner": ROOT/"tools/timing_eco_plan.py",
}
failed = False
for name, path in checks.items():
    ok = path.exists() and path.stat().st_size > 0
    print(f"{'PASS' if ok else 'FAIL'}  {name:28s} {path.relative_to(ROOT)}")
    failed |= not ok
sys.exit(1 if failed else 0)
