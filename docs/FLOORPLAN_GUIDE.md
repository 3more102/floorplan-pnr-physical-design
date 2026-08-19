# Floorplanning Guide

## Objective
Create a routable floorplan with enough whitespace for legalization, CTS, timing optimization, hold buffers, and routing.

## Recommended starting point
- Core utilization: 55–65% for a small standard-cell block.
- Aspect ratio: near 1.0 unless interface/macro constraints dictate otherwise.
- Core margin: enough for pin access and PG rings/straps.
- Keep macros away from narrow channels and avoid pin-dense edges where routing would be blocked.

## Floorplanning checklist
1. Confirm synthesized cell area and target utilization.
2. Create die/core boundary.
3. Place macros first if macros exist.
4. Reserve halos/channels around macros.
5. Place I/O pins by logical interface.
6. Define VDD/VSS nets and build the PG network.
7. Add tap/endcap cells if required by the library.
8. Check placement legality and preliminary congestion.
9. Estimate timing before detailed placement.
10. Freeze the floorplan only after congestion and PG checks are acceptable.

## Core-area estimate
If standard-cell area is A and target utilization is U:

    core_area = A / U

For a square core:

    core_width ~= core_height ~= sqrt(core_area)

The final dimensions must respect the placement-site grid and any macro geometry.

## What makes a floorplan good?
A good floorplan is not simply the smallest core. It provides enough routing capacity, short critical connectivity, clean macro channels, accessible pins, robust power delivery, and room for timing fixes.
