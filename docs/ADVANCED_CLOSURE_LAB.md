# Advanced Closure Lab

This extension turns the repository into a more realistic physical-design laboratory while preserving an evidence-first rule: configuration files and experiments are not physical results.

## 1. Multi-clock backend target

`backend_soc_mc_top` creates two independently constrained clock domains:

- `core_clk`: 5.0 ns period (200 MHz)
- `dma_clk`: 12.5 ns period (80 MHz)

The clocks are explicitly declared asynchronous. Pulse events cross domains through a two-flop toggle synchronizer. The multi-clock target is intended to exercise clock-domain-specific CTS, clock grouping, and setup/hold reporting. It is not a substitute for formal CDC signoff.

## 2. Pin planning

`scripts/openroad/00_pin_plan.tcl` groups clocks/reset on the left edge, request/data inputs on the bottom edge, and result/status outputs on the top edge. Override `PIN_H_LAYER` and `PIN_V_LAYER` for the actual platform before sourcing the script.

Pin planning goals:

1. reduce bus criss-crossing,
2. keep clock/reset entry clean,
3. preserve macro channels,
4. reduce top-level route detours,
5. make pin placement reproducible.

## 3. Macro placement

The macro path has two modes:

- **manual**: JSON plan -> generated `place_macro` Tcl,
- **auto**: OpenROAD Hier-RTLMP.

The example JSON is disabled because no real SRAM/IP physical views are shipped. Enable it only after real macro LEF/Liberty/GDS and matching instance names are integrated.

Commands:

```bash
make macro-plan
# then inside a loaded OpenROAD floorplan:
export MACRO_PLAN_MODE=manual
source scripts/openroad/10_macro_plan.tcl
```

For automatic macro placement use `MACRO_PLAN_MODE=auto` and inspect the generated placement report before accepting it.

## 4. Scan-aware physical implementation

`scripts/openroad/11_dft_plan.example.tcl` is inactive. It demonstrates the supported sequence:

1. DFT configuration,
2. scan replacement before placement,
3. global placement,
4. scan-plan report,
5. scan-chain execution.

Do not run it unless the loaded technology has legal scan replacement cells. The repository intentionally does not call `scan_opt` because current OpenROAD documents it as a no-op.

## 5. CTS tuning experiment

`make cts-matrix` creates 48 combinations of:

- clock NDR strategy,
- level balancing,
- obstruction awareness,
- delay-buffer derate.

Every row starts as `NOT_RUN`. Populate clock buffers/sinks, skew, latency, WNS and DRC only from completed runs. This experiment studies clock-tree balance and routability; it does not claim useful-skew optimization.

## 6. Post-CTS timing ECO

`scripts/openroad/12_post_cts_timing_eco.tcl` provides a controlled setup-then-hold repair loop. Run it only on a saved CTS checkpoint and compare pre/post reports. After routing, regenerate parasitics and all required corners before accepting an ECO.

`make eco-plan` creates `results/TIMING_ECO_PLAN.md` from existing parsed timing evidence. If measurements do not exist, the report stays `NOT_RUN`.

## 7. ORFS multi-clock target

```bash
export ORFS_ROOT=/path/to/OpenROAD-flow-scripts
make orfs-mc
```

This uses `scripts/orfs/config_mc.mk` and enables timing/routability-driven placement plus clock-skew reporting. Actual generated reports remain the source of truth for QoR.

## 8. Release criterion

Do not call the project timing-closed or tapeout-ready unless the following exist for the selected implementation:

- routed database/DEF,
- extracted parasitics,
- setup and hold evidence for required corners/modes,
- route/physical verification evidence,
- power-grid evidence,
- macro-view provenance when macros are used,
- equivalence/DFT evidence when those stages are part of the release flow.
