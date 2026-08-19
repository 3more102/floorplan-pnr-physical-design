#!/usr/bin/env python3
"""Summarize real OpenROAD timing reports without synthesizing missing data."""
from __future__ import annotations
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

SLACK_RE = re.compile(r"\bslack\s*(?:\([^)]*\))?\s*([-+]?\d+(?:\.\d+)?)", re.I)
START_RE = re.compile(r"^\s*Startpoint:\s*(.+?)\s*$", re.M)
END_RE = re.compile(r"^\s*Endpoint:\s*(.+?)\s*$", re.M)

def parse_report(path: Path) -> dict:
    if not path.exists() or path.stat().st_size == 0:
        return {"status": "NOT_RUN", "report": str(path.relative_to(ROOT)), "paths": []}
    text = path.read_text(errors="replace")
    starts = START_RE.findall(text)
    ends = END_RE.findall(text)
    slacks = [float(x) for x in SLACK_RE.findall(text)]
    n = min(len(starts), len(ends), len(slacks))
    paths = [
        {"startpoint": starts[i].strip(), "endpoint": ends[i].strip(), "slack": slacks[i]}
        for i in range(n)
    ]
    paths.sort(key=lambda x: x["slack"])
    return {
        "status": "MEASURED" if slacks else "PARSE_EMPTY",
        "report": str(path.relative_to(ROOT)),
        "worst_slack": min(slacks) if slacks else None,
        "negative_slack_count_in_report": sum(v < 0 for v in slacks),
        "parsed_path_count": n,
        "paths": paths[:10],
    }

setup_candidates = [REPORTS/"or_09_setup_paths.rpt", REPORTS/"or_06_setup.rpt", REPORTS/"or_05_route_setup.rpt"]
hold_candidates = [REPORTS/"or_09_hold_paths.rpt", REPORTS/"or_06_hold.rpt", REPORTS/"or_05_route_hold.rpt"]

def choose(candidates):
    return next((p for p in candidates if p.exists() and p.stat().st_size > 0), candidates[0])

summary = {"setup": parse_report(choose(setup_candidates)), "hold": parse_report(choose(hold_candidates))}
(RESULTS/"timing_triage.json").write_text(json.dumps(summary, indent=2) + "\n")

lines = ["# Timing Triage", "", "Generated only from reports that exist in `reports/`.", ""]
for kind in ("setup", "hold"):
    data = summary[kind]
    lines += [f"## {kind.title()}", "", f"Status: **{data['status']}**", ""]
    if data.get("worst_slack") is not None:
        lines += [f"Worst parsed slack: **{data['worst_slack']:.4f}**", "",
                  f"Negative-slack paths in parsed report: **{data['negative_slack_count_in_report']}**", ""]
        if data["paths"]:
            lines += ["| Slack | Startpoint | Endpoint |", "|---:|---|---|"]
            for p in data["paths"]:
                lines.append(f"| {p['slack']:.4f} | `{p['startpoint']}` | `{p['endpoint']}` |")
            lines.append("")
    else:
        lines += ["No timing-path metrics were parsed. Run the corresponding PnR/debug stage first.", ""]
(RESULTS/"TIMING_TRIAGE.md").write_text("\n".join(lines) + "\n")
print(f"Wrote {RESULTS/'timing_triage.json'} and {RESULTS/'TIMING_TRIAGE.md'}")
