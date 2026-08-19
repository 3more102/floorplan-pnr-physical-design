# ECO Closure Loop

Physical design rarely ends after the first detailed route. A credible project should show a controlled **engineering-change-order (ECO)** loop.

## Closure sequence

1. Freeze the failing checkpoint and archive reports.
2. Classify each issue: setup, hold, slew/cap/fanout, congestion, route DRC, antenna, power integrity, or functional/netlist ECO.
3. Make the smallest targeted change.
4. Legalize/incrementally route the affected region.
5. Re-extract parasitics when routing changed.
6. Re-run setup **and** hold checks; do not fix one mode by silently breaking another.
7. Re-run route/physical checks, antenna, and power-integrity checks affected by the change.
8. Compare pre/post QoR and document the cause/effect.

## Evidence to keep

- pre-ECO and post-ECO WNS/TNS,
- cell count/area delta,
- buffer/inverter count delta,
- route-violation delta,
- clock skew/latency delta if the clock network changed,
- extracted SPEF version/corner,
- screenshots of the modified region,
- exact script/commit used for the ECO.

The supplied `scripts/icc2/07_eco_closure.tcl` is deliberately generic because ICC2 options and signoff methodologies vary by release and technology.
