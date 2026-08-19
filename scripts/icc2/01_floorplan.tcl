source ../../config/icc2_setup.tcl
open_lib $DESIGN_LIB
open_block ${TOP_MODULE}/imported

# Core-first floorplanning. Utilization is intentionally moderate to leave room
# for CTS buffers, hold fixes, routing detours, and optimization.
initialize_floorplan \
    -core_utilization $CORE_UTILIZATION \
    -shape R \
    -side_ratio {1 1} \
    -core_offset $CORE_OFFSET

# Automatic pin placement is a starting point; refine by interface group for a
# real block or top-level chip.
place_pins -self

check_design -checks dp_pre_floorplan > ../../reports/01_pre_floorplan_check.rpt
check_design -checks dp_pre_macro_placement > ../../reports/01_pre_macro_check.rpt
report_utilization > ../../reports/01_floorplan_utilization.rpt
report_placement > ../../reports/01_floorplan_placement.rpt

save_block -as ${TOP_MODULE}/floorplan
write_def ../../results/01_floorplan.def
