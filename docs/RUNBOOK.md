# Runbook

## Fast repository check

```bash
make check
```

## Create the floorplanning experiment matrix

```bash
make matrix
```

## Direct educational OpenROAD/Sky130 path

```bash
export PDK_ROOT=/path/to/open_pdks/share/pdk
make synth-openroad
make pnr-openroad
```

## Maintained OpenROAD Flow Scripts path

```bash
export ORFS_ROOT=/path/to/OpenROAD-flow-scripts
make orfs
```

## ICC2 path

Edit `config/icc2_setup.tcl` with valid local NDM/technology paths, provide a synthesized netlist, then run:

```bash
make pnr-icc2
```

## What to capture from every real run

- tool/version and PDK/library identity,
- floorplan dimensions and utilization,
- placement density/congestion,
- post-CTS skew/latency,
- setup and hold WNS/TNS,
- routed wirelength/vias if reported,
- route/physical violations,
- area and power when the methodology supports them,
- screenshots of floorplan, PG, placement/congestion, CTS and routing.
