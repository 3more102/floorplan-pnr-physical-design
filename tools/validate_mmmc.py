#!/usr/bin/env python3
from pathlib import Path
import json, os, sys
ROOT = Path(__file__).resolve().parents[1]
cfg = ROOT/"config/mmmc_scenarios.example.json"
data = json.loads(cfg.read_text())
errors = 0
print("MMMC scenario readiness")
for sc in data.get("scenarios", []):
    name = sc.get("name", "<unnamed>")
    sdc = ROOT/sc.get("sdc", "")
    lib_env = sc.get("liberty_env", "")
    rcx_env = sc.get("rcx_rules_env", "")
    lib = os.getenv(lib_env, "") if lib_env else ""
    rcx = os.getenv(rcx_env, "") if rcx_env else ""
    checks = {
        "sdc": sdc.is_file(),
        lib_env or "liberty_env": bool(lib and Path(lib).is_file()),
        rcx_env or "rcx_rules_env": bool(rcx and Path(rcx).is_file()),
    }
    ready = all(checks.values())
    print(f"{'READY' if ready else 'TEMPLATE'}  {name}")
    for k,v in checks.items(): print(f"  {'PASS' if v else 'MISS'} {k}")
    errors += 0 if ready else 1
print("\nNo signoff claim is made for TEMPLATE scenarios.")
sys.exit(0)
