#!/usr/bin/env python3
"""Summarize aggregate counts from a generated OpenROAD report_cts file."""
from __future__ import annotations
import json
from pathlib import Path
import re


LABELS = {
    "clock_roots": r"clock[ \t]+roots?",
    "buffers_inserted": r"buffers?[ \t]+inserted",
    "clock_subnets": r"clock[ \t]+subnets?",
    "sinks": r"sinks?",
}
PATTERNS = {
    name: re.compile(
        rf"^[ \t]*(?:\[INFO[ \t]+CTS-\d+\][ \t]*)?"
        rf"(?:total[ \t]+number[ \t]+of[ \t]+)?{label}"
        rf"[ \t]*[:=][ \t]*([0-9]+)\.?[ \t]*$",
        re.IGNORECASE | re.MULTILINE,
    )
    for name, label in LABELS.items()
}


def parse_counts(text: str) -> dict[str, int | None]:
    """Use complete aggregate rows, never an adjacent log ID or a per-net count."""
    counts = {}
    for name, pattern in PATTERNS.items():
        values = {int(value) for value in pattern.findall(text)}
        # Repeated identical totals are harmless; conflicting totals are ambiguous.
        counts[name] = next(iter(values)) if len(values) == 1 else None
    return counts


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    reports, results = root / "reports", root / "results"
    results.mkdir(exist_ok=True)
    candidates = [reports / "or_09_cts_summary.rpt", reports / "or_04_cts_summary.rpt"]
    path = next((p for p in candidates if p.exists() and p.stat().st_size > 0), None)
    if path is None:
        data = {"status": "NOT_RUN", "report": str(candidates[0].relative_to(root)),
                **dict.fromkeys(LABELS)}
    else:
        counts = parse_counts(path.read_text(errors="replace"))
        status = "MEASURED" if any(value is not None for value in counts.values()) else "PARSE_EMPTY"
        data = {"status": status, "report": str(path.relative_to(root)), **counts}

    (results / "cts_summary.json").write_text(json.dumps(data, indent=2) + "\n")
    md = ["# CTS Summary", "", f"Status: **{data['status']}**", "", f"Source: `{data['report']}`", ""]
    for key in LABELS:
        value = data[key] if data[key] is not None else "NOT_AVAILABLE"
        md.append(f"- {key.replace('_', ' ').title()}: **{value}**")
    (results / "CTS_SUMMARY.md").write_text("\n".join(md) + "\n")
    print(f"Wrote {results / 'cts_summary.json'} and {results / 'CTS_SUMMARY.md'}")


if __name__ == "__main__":
    main()
