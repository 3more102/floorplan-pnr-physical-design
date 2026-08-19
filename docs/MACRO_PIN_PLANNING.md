# Macro and Pin Planning Methodology

## Macro inputs required

A real hard macro must have compatible physical and timing views. At minimum, verify the macro instance name, LEF abstract, Liberty timing model where applicable, power/ground pin naming, orientation legality, and integration license.

## Placement rules

- Place high-traffic macros close to their consumers.
- Face signal pins toward the logic they communicate with when practical.
- Reserve routing channels between adjacent macros.
- Apply halos to protect pin access and standard-cell placement.
- Avoid narrow notches and unusable placement islands.
- Re-run congestion after every meaningful macro movement.
- Validate macro power connectivity before detailed routing.

## Pin rules

- Group related buses.
- Avoid mixing high-fanout clock/reset entry with wide data buses.
- Keep pins off congested macro corners and PG-heavy regions.
- Use reproducible side/region constraints rather than relying on one random solution.
- Review feedthrough paths across the block before freezing the floorplan.

## Evidence to capture

1. macro coordinates/orientations,
2. halo/channel dimensions,
3. pin-placement Tcl,
4. pre-placement congestion estimate,
5. placed congestion map,
6. macro-interface timing paths,
7. PG connectivity around macros.
