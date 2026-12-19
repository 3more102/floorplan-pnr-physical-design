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

def archive_entry(zf: zipfile.ZipFile, path: Path) -> dict:
    name = path.relative_to(ROOT).as_posix()
    info = zipfile.ZipInfo.from_file(path, name)
    info.compress_type = zipfile.ZIP_DEFLATED
    digest = hashlib.sha256()
    size = 0
    # Hash and count the same bytes that go to the archive, even if an EDA
    # process appends to a report between the directory scan and this copy.
    with path.open("rb") as source, zf.open(info, "w", force_zip64=True) as member:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            member.write(chunk)
            digest.update(chunk)
            size += len(chunk)
    return {"path": name, "bytes": size, "sha256": digest.hexdigest()}


with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
    entries = [archive_entry(zf, path) for path in files]
    manifest = {
        "bundle_type": "backend_physical_design_evidence",
        "claim_policy": "Only existing files are included; absence of a report means no result is claimed.",
        "file_count": len(entries),
        "files": entries,
    }
    payload = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    zf.writestr(MANIFEST.relative_to(ROOT).as_posix(), payload)

MANIFEST.write_bytes(payload)
print(f"Created {OUT} with {len(entries)} evidence files")
