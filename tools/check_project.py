#!/usr/bin/env python3
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    'rtl/pnr_demo_top.sv',
    'tb/pnr_demo_tb.sv',
    'rtl/advanced/backend_compute_tile.sv',
    'rtl/advanced/backend_dma.sv',
    'rtl/advanced/backend_soc_top.sv',
    'tb/advanced/backend_soc_tb.sv',
    'constraints/pnr_demo_top.sdc',
    'constraints/backend_soc_top.sdc',
    'config/icc2_setup.tcl',
    'config/openroad_setup.tcl',
    'scripts/icc2/01_floorplan.tcl',
    'scripts/icc2/02_powerplan.tcl',
    'scripts/icc2/03_place_opt.tcl',
    'scripts/icc2/04_cts.tcl',
    'scripts/icc2/05_route.tcl',
    'scripts/openroad/01_floorplan.tcl',
    'scripts/openroad/02_power.tcl',
    'scripts/openroad/03_place.tcl',
    'scripts/openroad/04_cts.tcl',
    'scripts/openroad/05_route.tcl',
    'scripts/orfs/config.mk',
    'experiments/floorplan_matrix.py',
    'docs/ADVANCED_FLOORPLANNING.md',
    'docs/MCMM_SIGNOFF.md',
    'config/openroad_signoff_setup.tcl',
    'scripts/openroad/07_physical_finish.tcl',
    'scripts/openroad/08_extract_ir.tcl',
    'scripts/openroad/run_signoff_extensions.sh',
    'scripts/icc2/07_eco_closure.tcl',
    'docs/ECO_CLOSURE.md',
    'docs/POWER_INTEGRITY.md',
    'docs/DFT_PHYSICAL.md',
    'docs/SIGNOFF_CHECKLIST.md',
    'tools/build_dashboard.py',
    'tools/generate_run_report.py',
    'tools/report_gate.py',
    'tools/create_run_manifest.py',
    'scripts/openroad/09_debug_reports.tcl',
    'scripts/openroad/run_from.sh',
    'scripts/openroad/run_debug_reports.sh',
    'tools/timing_triage.py',
    'tools/cts_summary.py',
    'tools/validate_mmmc.py',
    'config/mmmc_scenarios.example.json',
    'docs/CLOSURE_DEBUG.md',
    'docs/RELEASE_HANDOFF.md',
    'constraints/low_power.example.upf',
    'docs/LOW_POWER_FLOORPLAN.md',
    'tools/build_evidence_bundle.py',
    'rtl/advanced/cdc_pulse_sync.sv',
    'rtl/advanced/backend_soc_mc_top.sv',
    'constraints/backend_soc_mc_top.sdc',
    'scripts/openroad/00_pin_plan.tcl',
    'scripts/openroad/10_macro_plan.tcl',
    'scripts/openroad/11_dft_plan.example.tcl',
    'scripts/openroad/12_post_cts_timing_eco.tcl',
    'scripts/orfs/config_mc.mk',
    'scripts/orfs/run_mc.sh',
    'experiments/cts_matrix.py',
    'tools/generate_macro_placement.py',
    'tools/timing_eco_plan.py',
    'docs/ADVANCED_CLOSURE_LAB.md',
    'docs/MACRO_PIN_PLANNING.md',
    'README.md',
]
missing = [p for p in required if not (ROOT / p).exists()]
if missing:
    print('Missing required files:')
    for p in missing: print(' -', p)
    sys.exit(1)

modules = {
    'rtl/pnr_demo_top.sv': 'pnr_demo_top',
    'rtl/advanced/backend_compute_tile.sv': 'backend_compute_tile',
    'rtl/advanced/backend_dma.sv': 'backend_dma',
    'rtl/advanced/backend_soc_top.sv': 'backend_soc_top',
    'rtl/advanced/cdc_pulse_sync.sv': 'cdc_pulse_sync',
    'rtl/advanced/backend_soc_mc_top.sv': 'backend_soc_mc_top',
}
for rel, mod in modules.items():
    txt = (ROOT/rel).read_text()
    assert re.search(rf'\bmodule\s+{re.escape(mod)}\b', txt), f'{mod} not found in {rel}'
    assert txt.count('module') >= txt.count('endmodule'), f'Suspicious module structure in {rel}'

for rel in ['constraints/pnr_demo_top.sdc', 'constraints/backend_soc_top.sdc']:
    sdc = (ROOT/rel).read_text()
    assert 'create_clock' in sdc and '-period 10.000' in sdc, f'Expected 100 MHz constraint missing in {rel}'
mc_sdc = (ROOT/'constraints/backend_soc_mc_top.sdc').read_text()
assert '-period 5.000' in mc_sdc and '-period 12.500' in mc_sdc, 'Expected multi-clock periods missing'
assert 'set_clock_groups -asynchronous' in mc_sdc, 'Expected async clock grouping missing'

for p in ROOT.rglob('*.tcl'):
    txt = p.read_text()
    if txt.count('{') != txt.count('}'):
        raise AssertionError(f'Brace count mismatch in {p.relative_to(ROOT)}')

matrix = ROOT/'results/floorplan_matrix.csv'
if matrix.exists():
    lines = matrix.read_text().splitlines()
    assert len(lines) == 46, f'Expected header + 45 experiment rows, got {len(lines)} lines'
    assert all('NOT_RUN' in line for line in lines[1:]), 'Generated matrix must not contain fabricated completed runs'

cts_matrix = ROOT/'results/cts_matrix.csv'
if cts_matrix.exists():
    lines = cts_matrix.read_text().splitlines()
    assert len(lines) == 49, f'Expected header + 48 CTS experiment rows, got {len(lines)} lines'
    assert all('NOT_RUN' in line for line in lines[1:]), 'CTS matrix must not contain fabricated completed runs'

print('PASS: project structure, RTL presence, constraints, Tcl braces, and experiment integrity')
