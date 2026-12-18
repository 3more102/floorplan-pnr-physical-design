#!/usr/bin/env python3
"""Rank completed floorplan experiments using only recorded, real metrics."""
from __future__ import annotations
import argparse, csv, math, sys
from pathlib import Path


FIELDS = ("run_id", "wns_ns", "tns_ns", "area_um2", "drc_count")


def rank_key(row):
    try:
        wns, tns, area, drc = (float(row.get(field)) for field in FIELDS[1:])
    except (TypeError, ValueError):
        return None
    if not all(math.isfinite(value) for value in (wns, tns, area, drc)):
        return None
    return (wns < 0, -wns, drc, area)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="?", default="results/floorplan_matrix.csv")
    args = ap.parse_args()
    path = Path(args.csv)
    if not path.exists():
        raise SystemExit(f"Missing {path}; run experiments/floorplan_matrix.py first")
    with path.open(newline="") as stream:
        completed = [
            row for row in csv.DictReader(stream)
            if (row.get("status") or "").upper() in {"PASS", "DONE", "COMPLETE"}
        ]
    ranked = [(key, row) for row in completed if (key := rank_key(row)) is not None]
    skipped = len(completed) - len(ranked)
    if skipped:
        print(f"Skipped {skipped} completed runs without finite QoR metrics.", file=sys.stderr)
    if not ranked:
        print("No completed experiments with finite QoR metrics; nothing to rank.")
        return
    ranked.sort(key=lambda item: item[0])
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows([row.get(field, "") for field in FIELDS] for _, row in ranked)

if __name__ == "__main__":
    main()
