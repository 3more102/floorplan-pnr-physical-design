#!/usr/bin/env python3
"""Summarize real OpenROAD timing reports without synthesizing missing data."""
from __future__ import annotations
from pathlib import Path
import json
import math
import re

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"
SLACK_LABEL = r"slack(?:[ \t]+\((?:MET|VIOLATED)\))?"
SLACK_RE = re.compile(
    rf"^[ \t]*(?:(?P<before>{NUMBER})[ \t]+{SLACK_LABEL}"
    rf"|{SLACK_LABEL}[ \t]+(?P<after>{NUMBER}))[ \t]*$",
    re.I | re.M,
)
START_RE = re.compile(r"^[ \t]*Startpoint:[ \t]*(\S[^\n]*)$", re.M)
END_RE = re.compile(r"^[ \t]*Endpoint:[ \t]*(\S[^\n]*)$", re.M)


def parse_report(path: Path) -> dict:
    if not path.exists() or path.stat().st_size == 0:
        return {"status": "NOT_RUN", "report": str(path.relative_to(ROOT)), "paths": []}
    text = path.read_text(errors="replace")
    starts = list(START_RE.finditer(text))
    paths = []
    incomplete = 0
    for i, start in enumerate(starts):
        # Never pair a slack or endpoint with a different startpoint.
        end_of_block = starts[i + 1].start() if i + 1 < len(starts) else len(text)
        block = text[start.end():end_of_block]
        endpoints = END_RE.findall(block)
        slacks = [float(m.group("before") or m.group("after")) for m in SLACK_RE.finditer(block)]
        if len(endpoints) != 1 or len(slacks) != 1 or not math.isfinite(slacks[0]):
            incomplete += 1
            continue
        paths.append({"startpoint": start.group(1).strip(),
                      "endpoint": endpoints[0].strip(), "slack": slacks[0]})

    paths.sort(key=lambda p: p["slack"])
    return {
        "status": "MEASURED" if paths else "PARSE_EMPTY",
        "report": str(path.relative_to(ROOT)),
        "worst_slack": paths[0]["slack"] if paths else None,
        "negative_slack_count_in_report": sum(p["slack"] < 0 for p in paths),
        "parsed_path_count": len(paths),
        "incomplete_path_count": incomplete,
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
    if data.get("incomplete_path_count"):
        lines += [f"Incomplete path records excluded: **{data['incomplete_path_count']}**", ""]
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
