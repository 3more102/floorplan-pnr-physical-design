#!/usr/bin/env python3
"""Gate real QoR metrics when present; never infer missing values."""
from pathlib import Path
import argparse, json, math, re

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'reports'
# Match the entire token so a decimal prefix cannot hide a malformed exponent.
SLACK = r'([+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?)(?=\s|$)'

def parse(patterns, paths):
    for p in paths:
        if not p.exists(): continue
        txt=p.read_text(errors='ignore')
        for pat in patterns:
            for m in re.finditer(pat, txt, re.I):
                value = float(m.group(1))
                if math.isfinite(value):
                    return value, p
    return None, None

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--targets', default='config/qor_targets.example.json')
    ap.add_argument('--strict', action='store_true', help='fail if a required metric is missing')
    args=ap.parse_args()
    cfg=json.loads((ROOT/args.targets).read_text())
    reports=list(R.glob('*.rpt'))
    wns,wp=parse([r'\bwns\s+' + SLACK,r'worst\s+slack\s+' + SLACK],reports)
    tns,tp=parse([r'\btns\s+' + SLACK,r'total\s+negative\s+slack\s+' + SLACK],reports)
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
