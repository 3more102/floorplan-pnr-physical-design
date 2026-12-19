#!/usr/bin/env python3
"""Check path availability for MMMC templates; do not assess signoff."""
import json
import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/mmmc_scenarios.example.json"


def validate_scenarios(data):
    scenarios = data.get("scenarios") if isinstance(data, dict) else None
    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError("scenarios must be a nonempty list")
    for idx, scenario in enumerate(scenarios, 1):
        if not isinstance(scenario, dict):
            raise ValueError(f"scenario {idx} must be an object")
        for key in ("name", "sdc", "liberty_env", "rcx_rules_env"):
            if not isinstance(scenario.get(key, ""), str):
                raise ValueError(f"scenario {idx} {key} must be a string")
    return scenarios


def env_file(name):
    value = os.getenv(name, "") if name else ""
    return bool(value and Path(value).is_file())


def main():
    try:
        scenarios = validate_scenarios(json.loads(CONFIG.read_text()))
    except (OSError, ValueError) as exc:
        print(f"MMMC configuration error: {exc}", file=sys.stderr)
        return 2

    print("MMMC scenario readiness")
    for scenario in scenarios:
        name = scenario.get("name", "<unnamed>")
        sdc = scenario.get("sdc", "")
        lib_env = scenario.get("liberty_env", "")
        rcx_env = scenario.get("rcx_rules_env", "")
        # Constraints, Liberty, and RCX are independent evidence roles even
        # when environment variable names are identical to a label or each other.
        checks = [
            ("sdc", bool(sdc and (ROOT / sdc).is_file())),
            (f"liberty_env ({lib_env})" if lib_env else "liberty_env", env_file(lib_env)),
            (f"rcx_rules_env ({rcx_env})" if rcx_env else "rcx_rules_env", env_file(rcx_env)),
        ]
        ready = all(present for _, present in checks)
        print(f"{'READY' if ready else 'TEMPLATE'}  {name}")
        for label, present in checks:
            print(f"  {'PASS' if present else 'MISS'} {label}")
    print("\nThis checks file availability only; no timing signoff is claimed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
