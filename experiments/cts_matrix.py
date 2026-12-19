#!/usr/bin/env python3
"""Generate a CTS tuning matrix without fabricating measurements."""
from itertools import product
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "cts_matrix.csv"

ndr = ["none", "root_only", "half", "full"]
balance = [0, 1]
obstruction = [0, 1]
derate = [0.0, 0.5, 1.0]

rows = []
for apply_ndr, balance_levels, obstruction_aware, delay_buffer_derate in product(ndr, balance, obstruction, derate):
    rows.append({
        "apply_ndr": apply_ndr,
        "balance_levels": balance_levels,
        "obstruction_aware": obstruction_aware,
        "delay_buffer_derate": delay_buffer_derate,
        "clock_buffers": "",
        "clock_sinks": "",
        "clock_skew_ns": "",
        "clock_latency_ns": "",
        "setup_wns_ns": "",
        "hold_wns_ns": "",
        "route_drc": "",
        "status": "NOT_RUN",
    })

OUT.parent.mkdir(parents=True, exist_ok=True)
try:
    with OUT.open("x", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
except FileExistsError:
    raise SystemExit(f"Refusing to overwrite existing experiment CSV: {OUT}. Move it before regenerating.")
print(f"Wrote {len(rows)} CTS experiments to {OUT.relative_to(ROOT)}")
