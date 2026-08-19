#!/usr/bin/env python3
"""Build a non-proprietary evidence handoff bundle from files that actually exist."""
from __future__ import annotations
from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "backend_evidence_bundle.zip"
MANIFEST = ROOT / "results" / "backend_evidence_manifest.json"

fixed = [
    ROOT/"README.md",
    ROOT/"PROJECT_STATUS.md",
    ROOT/"constraints/pnr_demo_top.sdc",
    ROOT/"constraints/backend_soc_top.sdc",
    ROOT/"constraints/dft_overlay.example.sdc",
    ROOT/"constraints/low_power.example.upf",
]
for d in (ROOT/"docs",):
    fixed.extend(sorted(d.glob("*.md")))

# Include generated evidence if it exists. Do not require it and do not invent it.
for d in (ROOT/"reports", ROOT/"results"):
    if d.exists():
        for p in sorted(d.iterdir()):
            if p.is_file() and p not in {OUT, MANIFEST} and p.name != ".gitkeep":
                fixed.append(p)

files = []
seen = set()
for p in fixed:
    if p.is_file() and p.resolve() not in seen:
        seen.add(p.resolve())
        files.append(p)

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

entries = [{
    "path": str(p.relative_to(ROOT)),
    "bytes": p.stat().st_size,
    "sha256": sha256(p),
} for p in files]
manifest = {
    "bundle_type": "backend_physical_design_evidence",
    "claim_policy": "Only existing files are included; absence of a report means no result is claimed.",
    "file_count": len(entries),
    "files": entries,
}
MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n")

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(MANIFEST, MANIFEST.relative_to(ROOT))
    for p in files:
        zf.write(p, p.relative_to(ROOT))

print(f"Created {OUT} with {len(entries)} evidence files")
