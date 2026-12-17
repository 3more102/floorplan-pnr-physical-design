# FloorPlan PnR Project

A portfolio-grade digital physical-design project covering:

**RTL -> Synthesis -> Floorplanning -> Power Planning -> Placement -> CTS -> Routing -> Timing/QoR -> Signoff Preparation**

The repository has two design levels:

- **`pnr_demo_top`** — compact smoke-test design for learning the flow quickly.
- **`backend_soc_top`** — hierarchical 4-tile compute + DMA design for more realistic floorplanning, congestion and QoR experiments.

No timing, power, DRC/LVS, IR/EM or GDS result is claimed until the corresponding EDA flow is actually run with valid technology data.

## What is included

```text
FloorPlan_PnR_Project/
├── rtl/
│   ├── pnr_demo_top.sv
│   └── advanced/                 # hierarchical backend SoC
├── tb/                           # smoke-test testbenches
├── constraints/                  # 100 MHz SDCs
├── config/                       # ICC2 + direct OpenROAD setup
├── scripts/
│   ├── icc2/                     # Synopsys ICC2 staged PnR
│   ├── openroad/                 # direct educational OpenROAD stages
│   └── orfs/                     # maintained OpenROAD Flow Scripts integration
├── experiments/                  # utilization/aspect/density studies
├── tools/                        # checks and QoR parsing/ranking
├── macros/                       # hard-SRAM integration guidance
├── reports/                      # generated reports
├── results/                      # checkpoints/DEF/ODB/experiment CSV
└── docs/                         # floorplan, PnR, MCMM and runbook notes
```

## 1. Static project verification

```bash
make check
```

This checks required files, top modules, clock constraints, Tcl brace balance, and verifies that the generated experiment matrix still contains only `NOT_RUN` rows until real EDA results are recorded.

## 2. Direct OpenROAD + Sky130 educational flow

Use this to understand individual stages and commands.

Prerequisites: Yosys, OpenROAD, an `open_pdks` Sky130 installation, and `PDK_ROOT` pointing to the directory containing `sky130A`.

```bash
export PDK_ROOT=/path/to/open_pdks/share/pdk
make synth-openroad
make pnr-openroad
```

Stages:

```text
Synthesis -> Floorplan -> PDN -> Placement -> CTS -> Global/Detail Route -> Final Timing/Area
```

## 3. OpenROAD Flow Scripts (ORFS) advanced path

The `scripts/orfs/config.mk` profile targets `backend_soc_top` and follows the standard ORFS design-configuration style.

```bash
export ORFS_ROOT=/path/to/OpenROAD-flow-scripts
make orfs
```

You can override floorplanning variables without editing the profile:

```bash
./scripts/orfs/run.sh CORE_UTILIZATION=50 CORE_ASPECT_RATIO=1.2 PLACE_DENSITY=0.60
```

## 4. Synopsys ICC2 path

Use this when you have a legal Synopsys environment plus technology/reference NDM libraries.

1. Edit `config/icc2_setup.tcl`.
2. Supply a real synthesized netlist.
3. Run:

```bash
make pnr-icc2
```

Stages:

```text
Import -> Floorplan -> Power Plan -> Place Opt -> CTS/Clock Opt -> Route/Route Opt -> Signoff-ready reports
```

## 5. Floorplanning design-space exploration

Create a 45-case experiment plan spanning:

- utilization: 45/50/55/60/65%,
- aspect ratio: 0.8/1.0/1.2,
- placement density: 0.58/0.62/0.66.

```bash
make matrix
```

The CSV is created with blank QoR fields and `NOT_RUN` status. Fill it only with real measurements from completed runs, then:

```bash
make qor
```

The ranking script prioritizes timing-clean runs, then WNS, DRC count and area. It does not generate or infer missing data.

## 6. Macro/SRAM floorplanning extension

`macros/README.md` explains how to add legal SRAM/IP physical and timing views. When macros are introduced, extend the exercise with halos/keepouts, channels, pin-facing orientation, macro PG connectivity, congestion analysis and macro-interface timing.

Do not commit proprietary/foundry macro views unless redistribution is explicitly permitted.

## 7. What a serious report should show

Capture from real tool runs:

1. synthesized cell/area summary,
2. initial die/core floorplan and utilization,
3. pin placement and macro plan if present,
4. power grid,
5. placement and congestion heat map,
6. post-CTS tree/skew/latency,
7. global/detailed routing,
8. post-route setup and hold WNS/TNS,
9. route/physical violations,
10. final area/utilization and any validated power metrics,
11. MCMM/PVT, extraction, DRC/LVS and IR/EM only when the required qualified setup exists.


## 7. Post-route physical finishing and analysis

After a successful direct OpenROAD route, the optional extension can run:

```text
Antenna re-check -> technology-specific filler insertion -> placement legality
-> optional OpenRCX extraction -> optional PDNSim IR/EM exploration
```

Configure only values you have verified for the installed PDK/platform:

```bash
export OPENROAD_FILLER_CELLS='verified_filler_master_list'
export OPENROAD_ENABLE_ANTENNA_REPAIR=1
export OPENROAD_DIODE_CELL='verified_antenna_diode_master'
export OPENROAD_RCX_RULES=/path/to/qualified/rcx.rules
export OPENROAD_ENABLE_IR=1
# optional source model:
export OPENROAD_VSRC_FILE=/path/to/block.vsrc

make pnr-openroad
make signoff-openroad
```

The scripts skip RC extraction and IR/EM when the required technology data is not supplied. This is intentional.

## 8. Reproducibility and QoR dashboard

```bash
make manifest
make dashboard
make run-report
make gate
```

- `results/run_manifest.json` records tool availability/environment without inventing results.
- `results/dashboard.html` displays only metrics parsed from reports that really exist.
- `results/PNR_RUN_REPORT.md` shows stage-by-stage artifact evidence and parsed QoR.
- `make gate` is non-strict by default and skips missing metrics. Use the checker in strict mode only after replacing the illustrative targets with your real project criteria.

## 9. ECO, DFT and signoff extensions

Additional guides now cover:

- `docs/ECO_CLOSURE.md` — controlled pre/post ECO closure loop,
- `docs/DFT_PHYSICAL.md` — scan-aware floorplanning and test-mode concerns,
- `docs/POWER_INTEGRITY.md` — static IR/EM methodology and evidence,
- `docs/SIGNOFF_CHECKLIST.md` — evidence-based backend completion gate.

An inactive `constraints/dft_overlay.example.sdc` is included for a future real scan-inserted netlist.

## 10. Closure/debug and checkpoint resume

The direct OpenROAD path now supports checkpoint-based resume and read-only debug reporting:

```bash
cd scripts/openroad
./run_from.sh 04_cts
cd ../..
make debug-reports
```

`make debug-reports` uses the most advanced available CTS-or-later `.odb` checkpoint and creates CTS structure, WNS/TNS, setup/hold path, area, floating-net, overdriven-net and route-status evidence. Python parsers then generate `results/TIMING_TRIAGE.md` and `results/CTS_SUMMARY.md`. Missing reports remain `NOT_RUN`/`NOT_AVAILABLE`.

For multi-corner/multi-mode preparation, `config/mmmc_scenarios.example.json` defines functional setup, functional hold and scan-shift template scenarios. `make mmmc-check` validates whether the named SDC, Liberty and RCX inputs actually exist; it does not convert a template into a signoff claim.

See `docs/CLOSURE_DEBUG.md` and `docs/RELEASE_HANDOFF.md`.

## 11. Low-power readiness and evidence handoff

`constraints/low_power.example.upf` and `docs/LOW_POWER_FLOORPLAN.md` add a deliberately inactive multi-voltage exercise. The default implementation remains single-voltage; child domains, isolation, level shifters and power switches must be enabled only with verified hierarchy and legal library/technology data.

Build a shareable evidence-only archive with checksums:

```bash
make evidence-bundle
```

The bundle includes only files that actually exist. Missing timing, DRC/LVS, extraction or IR/EM reports are not replaced with placeholder measurements.

## Important limitation

Detailed routing is not the same as foundry signoff. Production closure additionally depends on qualified extraction, MCMM/PVT analysis, physical verification rule decks, power-integrity analysis, ECO closure, and the project/foundry release criteria. See `docs/MCMM_SIGNOFF.md`.

## 12. Advanced macro/pin/multi-clock closure lab

A second advanced target, `backend_soc_mc_top`, adds independent 200 MHz core and 80 MHz DMA clocks with explicit asynchronous clock grouping and pulse synchronization. It is intended for multi-clock CTS/timing exercises, not CDC signoff.

New implementation helpers:

```bash
make macro-plan     # generate manual macro-placement Tcl; template is disabled by default
make cts-matrix     # create 48 CTS tuning cases, all initially NOT_RUN
make eco-plan       # build an ECO action plan from real timing evidence only
make orfs-mc        # run the multi-clock target with ORFS
```

`00_pin_plan.tcl` provides reproducible IO-side constraints. `10_macro_plan.tcl` supports manual plans or Hier-RTLMP when real hard macros are present. `11_dft_plan.example.tcl` stays inactive until a scan-compatible technology library is supplied. See `docs/ADVANCED_CLOSURE_LAB.md` and `docs/MACRO_PIN_PLANNING.md`.

### Timing triage regression

`make timing-triage` reads OpenROAD/OpenSTA path reports, including the numeric slack column before `slack (MET)` or `slack (VIOLATED)`. Only complete path records contribute to slack metrics; incomplete records are counted separately. Run `python3 -m unittest discover -s tests -v` to check path association and missing-report handling.
