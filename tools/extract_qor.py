#!/usr/bin/env python3
"""Extract simple QoR numbers from generated OpenROAD reports when available."""
from pathlib import Path
import re, csv

ROOT = Path(__file__).resolve().parents[1]
R = ROOT/'reports'
patterns = {
    'wns': [r'wns\s+(-?\d+(?:\.\d+)?)', r'worst\s+slack\s+(-?\d+(?:\.\d+)?)'],
    'tns': [r'tns\s+(-?\d+(?:\.\d+)?)', r'total\s+negative\s+slack\s+(-?\d+(?:\.\d+)?)'],
    'area': [r'Design\s+area\s+([0-9.]+)', r'area\s*=\s*([0-9.]+)'],
}

def first_value(files, pats):
    for f in files:
        if not f.exists(): continue
        txt=f.read_text(errors='ignore')
        for pat in pats:
            m=re.search(pat, txt, flags=re.I)
            if m: return m.group(1), f.name
    return '', ''

files=list(R.glob('or_06_*.rpt')) + list(R.glob('or_05_*.rpt'))
rows=[]
for name,pats in patterns.items():
    value,src=first_value(files,pats)
    rows.append((name,value,src))

out=ROOT/'results/qor_summary.csv'
out.parent.mkdir(exist_ok=True)
with out.open('w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['metric','value','source']); w.writerows(rows)
print(out)
