# Low-Power / UPF Floorplanning Readiness

The default project is single-voltage. This extension is a **readiness template** for future multi-voltage work, not a claim that a multi-voltage implementation has been completed.

## Why this changes floorplanning

Once blocks occupy different power domains, the floorplan must reserve space and connectivity for:

- voltage-domain regions,
- isolation and level-shifter placement,
- switched/always-on supply routing,
- power switches when required,
- always-on control paths,
- domain-specific PDN straps/rings,
- timing paths crossing voltage boundaries,
- power-state and test-mode constraints.

## Template

`constraints/low_power.example.upf` contains only a safe active top-domain declaration plus commented multi-domain examples. Do not uncomment child-domain intent until the synthesized hierarchy is confirmed and the required library cells/power semantics are qualified.

The current OpenROAD UPF utility documents `read_upf`, `create_power_domain`, `set_domain_area`, `set_domain_voltage`, `set_isolation`, `set_level_shifter`, interface-cell mapping and power-switch commands. Tool support and library mapping are not substitutes for foundry/library methodology.

## Suggested physical exercise

1. Keep `PD_TOP` as the always-on parent.
2. Select one compute tile as a candidate lower-voltage or switchable domain.
3. Reserve a rectangular voltage area around that tile.
4. Place boundary cells near the interface, not deep inside unrelated logic.
5. Build/verify domain-specific PG connectivity.
6. Check timing in functional, power-transition and scan/test modes.
7. Verify isolation behavior and level-shifter direction with the actual library.
8. Re-run IR/EM for each relevant power state.

## Evidence gate

Do not mark low-power implementation complete until the repository contains real evidence for:

- UPF accepted by the implementation tool,
- resolved domain membership,
- mapped legal isolation/level-shifter cells,
- power-domain placement/PG checks,
- cross-domain timing,
- power-state-aware verification,
- physical verification and power integrity.
