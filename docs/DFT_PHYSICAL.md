# DFT-Aware Physical Design

Scan insertion changes placement, routing, timing and test-mode clocking, so DFT must be considered before final floorplan closure.

## Physical-design concerns

- reserve utilization margin for scan muxing/lockup cells/test logic,
- keep scan-enable/test-mode control distribution manageable,
- cluster/reorder scan chains to reduce wirelength while preserving the DFT tool's legality rules,
- define separate functional and shift/capture timing modes,
- account for lockup latches when crossing clock domains or large skew regions,
- re-check congestion after scan reorder,
- keep test pins accessible in the top-level pin plan,
- re-run power analysis because scan shifting can create different switching patterns.

`constraints/dft_overlay.example.sdc` is intentionally inactive until a real scan-inserted netlist and test protocol are available.
