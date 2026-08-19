# PnR Flow

1. **Import / Initialize**
   - Load technology/reference libraries.
   - Read synthesized netlist.
   - Link design.
   - Read SDC constraints.

2. **Floorplan**
   - Set core utilization/aspect ratio/margins.
   - Place macros and pins.
   - Check geometry and preliminary congestion.

3. **Power Planning**
   - Define power/ground nets.
   - Build rails/rings/mesh/straps as required by the PDK.
   - Check PG connectivity and DRC.

4. **Placement**
   - Global placement.
   - Timing/congestion optimization.
   - Detailed placement and legalization.

5. **Clock Tree Synthesis**
   - Build clock network.
   - Control skew/insertion delay.
   - Repair setup/hold after CTS.

6. **Routing**
   - Global routing.
   - Detailed routing.
   - Post-route timing and DRC checks.

7. **Signoff Preparation**
   - Setup/hold reports.
   - Area/utilization/QoR.
   - Export DEF/netlist/SDC.
   - Then run technology-specific extraction, MCMM/PVT, DRC/LVS, IR drop, EM, density/fill, and GDS stream-out.
