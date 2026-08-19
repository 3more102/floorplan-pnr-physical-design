# Project Status

## Implemented

- [x] Small synthesizable PnR demo RTL
- [x] Small RTL smoke-test testbench
- [x] Hierarchical 4-tile backend SoC + DMA RTL
- [x] Advanced design testbench
- [x] 100 MHz timing constraints for both designs
- [x] Direct Sky130/Yosys synthesis script
- [x] Direct staged OpenROAD floorplan/PDN/place/CTS/route flow
- [x] OpenROAD Flow Scripts (`config.mk`) integration for advanced design
- [x] Synopsys ICC2 import/floorplan/PG/place/CTS/route/signoff-prep scripts
- [x] 45-point floorplan design-space experiment generator
- [x] QoR CSV ranking utility
- [x] Repository integrity/audit checks
- [x] Macro/SRAM integration guidance
- [x] MCMM/signoff methodology document
- [x] GitHub Actions structural checks
- [x] Correctly ordered optional antenna-repair hook before detailed route
- [x] Optional post-route antenna re-check and technology-specific filler stage
- [x] Optional OpenRCX extracted-RC/SPEF stage requiring a real rules file
- [x] Optional PDNSim static IR/EM analysis hook
- [x] ECO-closure methodology + ICC2 routed ECO template
- [x] DFT-aware physical-design guide + inactive scan SDC overlay example
- [x] Evidence-based backend signoff checklist
- [x] Reproducibility run-manifest generator
- [x] HTML QoR dashboard that preserves `NOT_RUN` when evidence is absent
- [x] Non-strict/strict report gating utility
- [x] Checkpoint/resume wrapper for direct OpenROAD stages
- [x] CTS structural report generation with `report_cts`
- [x] Read-only post-CTS/post-route debug-report stage
- [x] Setup/hold timing-path triage parser with explicit `NOT_RUN` behavior
- [x] CTS summary JSON/Markdown parser
- [x] MMMC scenario-readiness manifest and validator
- [x] Backend release/handoff evidence checklist
- [x] Low-power/UPF floorplanning readiness template (inactive by default)
- [x] Evidence-only release bundle with SHA-256 manifest
- [x] Multi-clock backend target with 200 MHz core / 80 MHz DMA constraints
- [x] CDC pulse synchronizer exercise for asynchronous clock domains
- [x] Reproducible OpenROAD IO pin-planning hook
- [x] Manual macro-plan JSON -> OpenROAD `place_macro` generator (disabled by default)
- [x] Hier-RTLMP macro-planning hook for designs that contain real macros
- [x] 48-case CTS balance/routability tuning matrix with `NOT_RUN` defaults
- [x] Inactive scan-replacement/scan-chain planning example
- [x] Post-CTS setup/hold ECO helper and evidence-driven ECO planner
- [x] Multi-clock ORFS profile with timing/routability-driven placement

## Intentionally not claimed

- [ ] Real synthesis/PPA numbers in this environment
- [ ] Real post-route WNS/TNS
- [ ] Real congestion or DRC counts
- [ ] DRC/LVS signoff
- [ ] Extracted-RC MCMM/PVT closure
- [ ] IR-drop / EM signoff
- [ ] Scan-inserted/ATPG-tested netlist
- [ ] Tapeout-ready GDSII

Those require the corresponding EDA executables, qualified technology views/rule decks, real activity/source assumptions and actual completed runs. The repository infrastructure is designed to expose missing evidence rather than convert missing data into claimed results.
