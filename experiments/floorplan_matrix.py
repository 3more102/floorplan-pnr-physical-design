#!/usr/bin/env python3
"""Generate an ORFS floorplan experiment matrix without inventing PPA results."""
from __future__ import annotations
import argparse, csv, itertools
from pathlib import Path

DEFAULT_UTILS = [45, 50, 55, 60, 65]
DEFAULT_ASPECTS = [0.8, 1.0, 1.2]
DEFAULT_DENSITIES = [0.58, 0.62, 0.66]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/floorplan_matrix.csv")
    ap.add_argument("--orfs-runner", default="./scripts/orfs/run.sh")
    args = ap.parse_args()

    rows = []
    for util, aspect, density in itertools.product(DEFAULT_UTILS, DEFAULT_ASPECTS, DEFAULT_DENSITIES):
        run_id = f"u{util}_a{aspect:.1f}_d{density:.2f}".replace(".", "p")
        cmd = (
            f"{args.orfs_runner} CORE_UTILIZATION={util} "
            f"CORE_ASPECT_RATIO={aspect:.1f} PLACE_DENSITY={density:.2f}"
        )
        rows.append({
            "run_id": run_id,
            "core_utilization_pct": util,
            "aspect_ratio": f"{aspect:.1f}",
            "place_density": f"{density:.2f}",
            "status": "NOT_RUN",
            "wns_ns": "",
            "tns_ns": "",
            "area_um2": "",
            "drc_count": "",
            "command": cmd,
        })

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        with out.open("x", newline="") as f:
            w = csv.DictWriter(f, fieldnames=rows[0].keys())
            w.writeheader(); w.writerows(rows)
    except FileExistsError:
        raise SystemExit(f"Refusing to overwrite existing experiment CSV: {out}. Move it before regenerating.")
    print(f"Wrote {len(rows)} planned experiments to {out}")

if __name__ == "__main__":
    main()
