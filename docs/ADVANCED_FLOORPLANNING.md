# Advanced Floorplanning Study

## Objective

Use `backend_soc_top` to study how core utilization, aspect ratio, placement density, hierarchy, pin distribution, and power delivery affect routability and timing.

## Recommended experiment sequence

1. Synthesize once with fixed RTL/constraints.
2. Sweep core utilization at 45/50/55/60/65%.
3. Sweep aspect ratio around 0.8/1.0/1.2.
4. Sweep placement density conservatively around 0.58/0.62/0.66.
5. For each run record actual WNS, TNS, area, route DRC count, congestion, clock skew/latency, and runtime.
6. Reject configurations with unresolved placement/routing violations even if area is smaller.
7. Compare the best timing-clean/routable candidates rather than selecting by utilization alone.

`experiments/floorplan_matrix.py` creates a 45-run matrix with all metrics initially blank and status `NOT_RUN`. This prevents accidental presentation of invented results.

## Macro-aware extension

When hard SRAM/IP macros are available, the floorplan stage should additionally consider:

- macro halos/keepouts,
- macro-to-macro channels,
- pin-facing orientation,
- macro PG connections,
- routing blockages where needed,
- feed-through and high-fanout paths,
- congestion around macro corners,
- timing between macro interfaces and nearby logic.

Macro placement must be based on the legal orientations and pin geometry of the actual macro abstract.
