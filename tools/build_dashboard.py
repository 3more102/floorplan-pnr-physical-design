#!/usr/bin/env python3
"""Build a self-contained HTML run dashboard from reports that actually exist."""
from pathlib import Path
import html, re, datetime

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
OUT = ROOT / "results" / "dashboard.html"


def find_float(patterns, files):
    for path in files:
        if not path.exists():
            continue
        txt = path.read_text(errors="ignore")
        for pat in patterns:
            m = re.search(pat, txt, re.I)
            if m:
                return m.group(1), str(path.relative_to(ROOT))
    return "NOT_RUN", ""


def route_drc():
    p = REPORTS / "or_05_drc.rpt"
    if not p.exists():
        return "NOT_RUN", ""
    txt = p.read_text(errors="ignore")
    pats = [r"(?i)total\s+(?:drc\s+)?violations?\s*[:=]\s*(\d+)", r"(?i)violations?\s*[:=]\s*(\d+)"]
    for pat in pats:
        m = re.search(pat, txt)
        if m:
            return m.group(1), str(p.relative_to(ROOT))
    return "REPORT_PRESENT", str(p.relative_to(ROOT))

files = list(REPORTS.glob("*.rpt"))
wns, wns_src = find_float([r"\bwns\s+(-?\d+(?:\.\d+)?)", r"worst\s+slack\s+(-?\d+(?:\.\d+)?)"], files)
tns, tns_src = find_float([r"\btns\s+(-?\d+(?:\.\d+)?)", r"total\s+negative\s+slack\s+(-?\d+(?:\.\d+)?)"], files)
area, area_src = find_float([r"Design\s+area\s+([0-9.]+)", r"area\s*[=:]\s*([0-9.]+)"], files)
drc, drc_src = route_drc()

metrics = [
    ("WNS", wns, "ns", wns_src),
    ("TNS", tns, "ns", tns_src),
    ("Design area", area, "tool units", area_src),
    ("Route DRC", drc, "", drc_src),
]

report_rows = []
for p in sorted(REPORTS.glob("*")):
    if p.is_file() and p.name != ".gitkeep":
        report_rows.append((str(p.relative_to(ROOT)), p.stat().st_size))

cards = "\n".join(
    f"<div class='card'><h3>{html.escape(name)}</h3><div class='value'>{html.escape(value)} {html.escape(unit)}</div><small>{html.escape(src or 'no report parsed')}</small></div>"
    for name, value, unit, src in metrics
)
rows = "\n".join(f"<tr><td>{html.escape(name)}</td><td>{size}</td></tr>" for name,size in report_rows) or "<tr><td colspan='2'>No generated reports yet</td></tr>"

stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(f"""<!doctype html>
<html><head><meta charset='utf-8'><title>FloorPlan PnR QoR Dashboard</title>
<style>
body{{font-family:Arial,sans-serif;max-width:1100px;margin:40px auto;padding:0 20px;line-height:1.45}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}}
.card{{border:1px solid #ccc;border-radius:12px;padding:18px}} .value{{font-size:1.55rem;font-weight:700;margin:8px 0}}
table{{border-collapse:collapse;width:100%;margin-top:18px}} th,td{{border-bottom:1px solid #ddd;text-align:left;padding:9px}}
.note{{padding:12px;border:1px solid #ccc;border-radius:8px}}
</style></head><body>
<h1>FloorPlan PnR QoR Dashboard</h1>
<p class='note'><strong>Integrity rule:</strong> NOT_RUN means no parseable generated evidence exists. This dashboard never invents missing metrics.</p>
<div class='grid'>{cards}</div>
<h2>Generated report inventory</h2><table><tr><th>Report</th><th>Bytes</th></tr>{rows}</table>
<p><small>Dashboard generated {html.escape(stamp)} UTC.</small></p>
</body></html>""")
print(OUT)
