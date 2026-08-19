source ../../config/icc2_setup.tcl
open_lib $DESIGN_LIB
open_block ${TOP_MODULE}/powerplan

set_app_options -name place.coarse.continue_on_missing_scandef -value true
place_opt

check_legality > ../../reports/03_placement_legality.rpt
report_placement > ../../reports/03_placement.rpt
report_utilization > ../../reports/03_utilization.rpt
report_qor > ../../reports/03_qor.rpt
report_timing -max_paths 20 > ../../reports/03_timing_setup.rpt

save_block -as ${TOP_MODULE}/placed
write_def ../../results/03_placed.def
