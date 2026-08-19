# Power Integrity: IR Drop and EM

A power grid that routes successfully is not automatically electrically adequate.

## Static IR workflow

1. Validate VDD/VSS connectivity and eliminate floating PG shapes.
2. Use a physically meaningful voltage-source model (block pins, straps, or bump map).
3. Provide realistic instance power/activity assumptions.
4. Solve the power network and inspect worst voltage drop spatially.
5. Inspect high-current-density segments for electromigration risk.
6. Strengthen straps/vias, redistribute load, or add qualified decaps where justified.
7. Re-run placement/routing/timing after physical changes.

The optional OpenROAD extension uses PDNSim only when `OPENROAD_ENABLE_IR=1`. If `OPENROAD_VSRC_FILE` is omitted it can use the tool's `FULL` source model for exploration, but that is not a package-accurate signoff model.

## Do not claim

- IR-drop closure without a credible source/load model,
- EM closure without technology current-density limits and appropriate analysis,
- dynamic IR closure from a static-only analysis,
- tapeout readiness from PDN generation alone.
