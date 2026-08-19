#!/usr/bin/env python3
"""Extract OpenROAD report_cts counts when a real CTS report is available."""
from __future__ import annotations
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT/"reports"
RESULTS = ROOT/"results"
RESULTS.mkdir(exist_ok=True)

candidates = [REPORTS/"or_09_cts_summary.rpt", REPORTS/"or_04_cts_summary.rpt"]
path = next((p for p in candidates if p.exists() and p.stat().st_size > 0), candidates[0])

patterns = {
    "clock_roots": re.compile(r"clock\s+roots?\D+(\d+)", re.I),
    "buffers_inserted": re.compile(r"buffers?\s+inserted\D+(\d+)", re.I),
    "clock_subnets": re.compile(r"clock\s+subnets?\D+(\d+)", re.I),
    "sinks": re.compile(r"\bsinks?\D+(\d+)", re.I),
}

if not path.exists() or path.stat().st_size == 0:
    data = {"status": "NOT_RUN", "report": str(path.relative_to(ROOT)), **{k: None for k in patterns}}
else:
    text = path.read_text(errors="replace")
    data = {"status": "MEASURED", "report": str(path.relative_to(ROOT))}
    for key, rx in patterns.items():
        m = rx.search(text)
        data[key] = int(m.group(1)) if m else None
    if all(data[k] is None for k in patterns):
        data["status"] = "PARSE_EMPTY"

(RESULTS/"cts_summary.json").write_text(json.dumps(data, indent=2) + "\n")
md = ["# CTS Summary", "", f"Status: **{data['status']}**", "", f"Source: `{data['report']}`", ""]
for key in patterns:
    value = data[key] if data[key] is not None else "NOT_AVAILABLE"
    md.append(f"- {key.replace('_',' ').title()}: **{value}**")
(RESULTS/"CTS_SUMMARY.md").write_text("\n".join(md) + "\n")
print(f"Wrote {RESULTS/'cts_summary.json'} and {RESULTS/'CTS_SUMMARY.md'}")
