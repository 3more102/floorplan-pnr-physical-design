#!/usr/bin/env python3
"""Rank completed floorplan experiments using only recorded, real metrics."""
from __future__ import annotations
import argparse, csv
from pathlib import Path


def fnum(x, default=float("inf")):
    try: return float(x)
    except (TypeError, ValueError): return default


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="?", default="results/floorplan_matrix.csv")
    args = ap.parse_args()
    path = Path(args.csv)
    if not path.exists():
        raise SystemExit(f"Missing {path}; run experiments/floorplan_matrix.py first")
    rows = list(csv.DictReader(path.open()))
    completed = [r for r in rows if r.get("status", "").upper() in {"PASS", "DONE", "COMPLETE"}]
    if not completed:
        print("No completed experiments recorded; nothing to rank.")
        return
    completed.sort(key=lambda r: (
        0 if fnum(r.get("wns_ns"), -1e9) >= 0 else 1,
        -fnum(r.get("wns_ns"), -1e9),
        fnum(r.get("drc_count")),
        fnum(r.get("area_um2")),
    ))
    print("run_id,wns_ns,tns_ns,area_um2,drc_count")
    for r in completed:
        print(",".join(r.get(k, "") for k in ["run_id","wns_ns","tns_ns","area_um2","drc_count"]))

if __name__ == "__main__":
    main()
