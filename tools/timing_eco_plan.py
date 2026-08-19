#!/usr/bin/env python3
"""Build a conservative ECO action plan from existing timing triage evidence."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "timing_triage.json"
OUT = ROOT / "results" / "TIMING_ECO_PLAN.md"

status = "NOT_RUN"
setup = hold = None
if SRC.exists():
    try:
        data = json.loads(SRC.read_text())
        # Keep schema-agnostic: only consume explicit numeric WNS values if present.
        def pick(obj, keys):
            if isinstance(obj, dict):
                for k in keys:
                    v = obj.get(k)
                    if isinstance(v, (int, float)):
                        return float(v)
                for v in obj.values():
                    got = pick(v, keys)
                    if got is not None:
                        return got
            elif isinstance(obj, list):
                for v in obj:
                    got = pick(v, keys)
                    if got is not None:
                        return got
            return None
        setup = pick(data, {"setup_wns", "setup_wns_ns", "wns_setup"})
        hold = pick(data, {"hold_wns", "hold_wns_ns", "wns_hold"})
        if setup is not None or hold is not None:
            status = "EVIDENCE_AVAILABLE"
    except Exception:
        pass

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
    if setup is not None:
        lines.append(f"- Measured setup WNS: `{setup:.4f} ns` — " + ("setup repair required." if setup < 0 else "no negative setup WNS detected."))
    if hold is not None:
        lines.append(f"- Measured hold WNS: `{hold:.4f} ns` — " + ("hold repair required." if hold < 0 else "no negative hold WNS detected."))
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
