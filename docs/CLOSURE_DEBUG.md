# Closure and Debug Workflow

This extension makes the direct OpenROAD path easier to diagnose after placement, CTS and routing.

## Resume from a checkpoint

Each direct-flow stage writes an OpenDB (`.odb`) checkpoint. Resume without repeating earlier stages:

```bash
cd scripts/openroad
./run_from.sh 04_cts
```

The wrapper verifies the prerequisite checkpoint before launching OpenROAD.

## CTS evidence

`04_cts.tcl` now emits `reports/or_04_cts_summary.rpt` with OpenROAD `report_cts`. The command reports structural CTS metrics including clock roots, inserted buffers, clock subnets and sinks.

After CTS or routing, run:

```bash
make debug-reports
```

This creates raw timing/CTS/structural reports plus:

- `results/cts_summary.json`
- `results/CTS_SUMMARY.md`
- `results/timing_triage.json`
- `results/TIMING_TRIAGE.md`

The parsers return `NOT_RUN`/`PARSE_EMPTY` rather than manufacturing values.

## Timing triage order

1. Confirm the active clock and SDC.
2. Inspect WNS/TNS.
3. Classify setup versus hold.
4. Inspect the worst endpoints and repeated startpoint/endpoint regions.
5. Check placement/utilization and route congestion before over-sizing cells.
6. After CTS, use propagated clocks and fix setup before hold.
7. Re-run routing/extraction after physical ECOs.

## Congestion and heatmaps

The routing stage already writes a global-routing congestion report. For interactive debug, open a saved ODB in the OpenROAD GUI and inspect Routing, Placement, RUDY and IRDrop heatmaps when the underlying analysis exists. Heatmap screenshots are evidence only when captured from a real run.

## MMMC scenario readiness

`config/mmmc_scenarios.example.json` is a manifest, not a signoff setup. Point its named environment variables at qualified Liberty and RC-extraction rule files, then run:

```bash
make mmmc-check
```

A scenario stays `TEMPLATE` until all required files exist.
