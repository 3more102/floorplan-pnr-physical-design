#!/usr/bin/env python3
"""Generate an evidence-based Markdown summary of the current PnR run."""
from pathlib import Path
import datetime, re

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'reports'
RES=ROOT/'results'
OUT=RES/'PNR_RUN_REPORT.md'

stages=[
    ('Synthesis', ROOT/'netlist/pnr_demo_top_synth.v'),
    ('Floorplan', RES/'or_01_floorplan.odb'),
    ('Power plan', RES/'or_02_power.odb'),
    ('Placement', RES/'or_03_placed.odb'),
    ('CTS', RES/'or_04_cts.odb'),
    ('Detailed route', RES/'or_05_routed.odb'),
    ('Physical finish', RES/'or_07_finished.odb'),
    ('Post-route analysis', RES/'or_08_analyzed.odb'),
    ('Extracted SPEF', RES/'pnr_demo_top_extracted.spef'),
]

def metric(patterns, candidates):
    for p in candidates:
        if not p.exists(): continue
        txt=p.read_text(errors='ignore')
        for pat in patterns:
            m=re.search(pat,txt,re.I)
            if m: return m.group(1), str(p.relative_to(ROOT))
    return 'NOT_RUN',''

reports=list(R.glob('*.rpt'))
wns,wns_src=metric([r'\bwns\s+(-?\d+(?:\.\d+)?)',r'worst\s+slack\s+(-?\d+(?:\.\d+)?)'],reports)
tns,tns_src=metric([r'\btns\s+(-?\d+(?:\.\d+)?)',r'total\s+negative\s+slack\s+(-?\d+(?:\.\d+)?)'],reports)
area,area_src=metric([r'Design\s+area\s+([0-9.]+)',r'area\s*[=:]\s*([0-9.]+)'],reports)

lines=['# PnR Run Report','',f'Generated: {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")} UTC','',
       '> Evidence policy: a stage is COMPLETE only when its expected generated artifact exists. Missing metrics remain `NOT_RUN`.','',
       '## Stage status','', '| Stage | Status | Evidence |','|---|---|---|']
for name,path in stages:
    ok=path.exists() and path.stat().st_size>0
    lines.append(f'| {name} | {"COMPLETE" if ok else "NOT_RUN"} | `{path.relative_to(ROOT)}` |')
lines += ['', '## Parsed QoR', '', '| Metric | Value | Source |','|---|---:|---|',
          f'| WNS | {wns} | {f"`{wns_src}`" if wns_src else "—"} |',
          f'| TNS | {tns} | {f"`{tns_src}`" if tns_src else "—"} |',
          f'| Area | {area} | {f"`{area_src}`" if area_src else "—"} |',
          '', '## Required signoff evidence still external to this summary', '',
          '- MCMM/PVT timing closure with qualified libraries/corners.',
          '- Foundry/qualified DRC and LVS.',
          '- Process-qualified density/fill checks.',
          '- IR/EM with justified voltage-source and activity/current assumptions.',
          '- Final ECO re-verification after every layout/netlist change.',
          '']
OUT.write_text('\n'.join(lines))
print(OUT)
