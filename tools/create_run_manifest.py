#!/usr/bin/env python3
"""Record reproducibility metadata without claiming EDA results."""
from pathlib import Path
import datetime, json, os, platform, shutil, subprocess

ROOT=Path(__file__).resolve().parents[1]

def version(cmd):
    exe=shutil.which(cmd)
    if not exe: return None
    for flag in ('-version', '--version', '-V'):
        try:
            result = subprocess.run(
                [exe, flag], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, timeout=5,
            )
        except (OSError, subprocess.TimeoutExpired, UnicodeError):
            continue
        # Unsupported flags often print help or an error; that is not a version.
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip().splitlines()[0]
    return 'available-version-unresolved'

manifest={
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
    'host': {'platform': platform.platform(), 'python': platform.python_version()},
    'tools': {k:version(k) for k in ['yosys','openroad','icc2_shell']},
    'environment': {
        'PDK_ROOT_set': bool(os.getenv('PDK_ROOT')),
        'ORFS_ROOT_set': bool(os.getenv('ORFS_ROOT')),
        'OPENROAD_RCX_RULES_set': bool(os.getenv('OPENROAD_RCX_RULES')),
        'OPENROAD_ENABLE_IR': os.getenv('OPENROAD_ENABLE_IR','0'),
    },
    'claim_policy': 'Tool availability and environment only; no PPA/timing/signoff result is inferred.'
}
try:
    sha=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True,stderr=subprocess.DEVNULL).strip()
    manifest['git_commit']=sha
    dirty=subprocess.check_output(['git','-C',str(ROOT),'status','--porcelain'],text=True,stderr=subprocess.DEVNULL)
    manifest['git_dirty']=bool(dirty.strip())
except Exception:
    manifest['git_commit']=None
    manifest['git_dirty']=None
out=ROOT/'results/run_manifest.json'
out.write_text(json.dumps(manifest,indent=2)+'\n')
print(out)
