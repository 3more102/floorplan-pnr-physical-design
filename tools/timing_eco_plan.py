#!/usr/bin/env python3
"""Build a conservative ECO action plan from existing timing triage evidence."""
from pathlib import Path
import json
import math

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "timing_triage.json"
OUT = ROOT / "results" / "TIMING_ECO_PLAN.md"

def finite_number(value):
    if type(value) in (int, float):
        try:
            value = float(value)
        except OverflowError:
            return None
        if math.isfinite(value):
            return value
    return None


def pick(obj, keys):
    """Read older reports with explicit setup/hold WNS aliases."""
    if isinstance(obj, dict):
        for key in keys:
            value = finite_number(obj.get(key))
            if value is not None:
                return value
        children = obj.values()
    elif isinstance(obj, list):
        children = obj
    else:
        return None
    for child in children:
        value = pick(child, keys)
        if value is not None:
            return value
    return None


def stage_slack(data, stage):
    section = data.get(stage) if isinstance(data, dict) else None
    if isinstance(section, dict) and "status" in section:
        # Current timing_triage.py emits path-report minima, not a guaranteed
        # exhaustive signoff WNS, and does not record the report time unit.
        if section["status"] == "MEASURED":
            return finite_number(section.get("worst_slack")), False
        return None, False
    return pick(data, (f"{stage}_wns_ns", f"{stage}_wns", f"wns_{stage}")), True


try:
    data = json.loads(SRC.read_text()) if SRC.is_file() else {}
except (OSError, ValueError):
    data = {}
setup, setup_legacy = stage_slack(data, "setup")
hold, hold_legacy = stage_slack(data, "hold")
status = "EVIDENCE_AVAILABLE" if setup is not None or hold is not None else "NOT_RUN"

lines = [
    "# Timing ECO Plan",
    "",
    f"Status: **{status}**",
    "",
    "This file never invents violations. Actions below become applicable only when corresponding measured timing evidence exists.",
    "",
]
if status == "NOT_RUN":
    lines += [
        "No numeric setup/hold evidence was found in `results/timing_triage.json`.",
        "",
        "Recommended next evidence step: run post-CTS or post-route timing reports, regenerate `make timing-triage`, then rerun this target.",
    ]
else:
    for stage, value, legacy in (("setup", setup, setup_legacy), ("hold", hold, hold_legacy)):
        if value is None:
            continue
        label = f"Measured {stage} WNS" if legacy else f"Worst parsed {stage} slack"
        unit = "ns" if legacy else "report time units"
        action = (f"{stage} repair required." if value < 0
                  else f"no negative {stage} slack detected.")
        lines.append(f"- {label}: `{value:.4f} {unit}` — {action}")
    lines += [
        "",
        "## Controlled ECO sequence",
        "",
        "1. Save the pre-ECO checkpoint and timing reports.",
        "2. Repair setup first with a small explicit margin.",
        "3. Repair hold without allowing new setup violations unless the project explicitly accepts that tradeoff.",
        "4. Re-legalize placement, re-route incrementally, and regenerate parasitics.",
        "5. Re-run setup/hold across every enabled analysis corner before accepting the ECO.",
    ]
OUT.write_text("\n".join(lines) + "\n")
print(f"Wrote {OUT.relative_to(ROOT)}")
