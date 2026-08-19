#!/usr/bin/env python3
"""Gate real QoR metrics when present; never infer missing values."""
from pathlib import Path
import argparse, json, re, sys

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'reports'

def parse(patterns, paths):
    for p in paths:
        if not p.exists(): continue
        txt=p.read_text(errors='ignore')
        for pat in patterns:
            m=re.search(pat,txt,re.I)
            if m: return float(m.group(1)), p
    return None, None

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--targets', default='config/qor_targets.example.json')
    ap.add_argument('--strict', action='store_true', help='fail if a required metric is missing')
    args=ap.parse_args()
    cfg=json.loads((ROOT/args.targets).read_text())
    reports=list(R.glob('*.rpt'))
    wns,wp=parse([r'\bwns\s+(-?\d+(?:\.\d+)?)',r'worst\s+slack\s+(-?\d+(?:\.\d+)?)'],reports)
    tns,tp=parse([r'\btns\s+(-?\d+(?:\.\d+)?)',r'total\s+negative\s+slack\s+(-?\d+(?:\.\d+)?)'],reports)
    checks=[('WNS',wns,cfg.get('min_wns_ns'),'>='),('TNS',tns,cfg.get('min_tns_ns'),'>=')]
    failed=False
    for name,val,target,op in checks:
        if target is None: continue
        if val is None:
            print(f"{'FAIL' if args.strict else 'SKIP'} {name}: metric not found")
            failed |= args.strict
        else:
            ok=val>=float(target)
            print(f"{'PASS' if ok else 'FAIL'} {name}: {val} {op} {target}")
            failed |= not ok
    return 1 if failed else 0

if __name__=='__main__':
    raise SystemExit(main())
