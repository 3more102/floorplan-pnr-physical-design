source ../../config/icc2_setup.tcl
open_lib $DESIGN_LIB
open_block ${TOP_MODULE}/cts

route_auto
route_opt

check_routes > ../../reports/05_route_check.rpt
report_route_status > ../../reports/05_route_status.rpt
report_qor > ../../reports/05_route_qor.rpt
report_timing -delay_type max -max_paths 30 > ../../reports/05_route_setup.rpt
report_timing -delay_type min -max_paths 30 > ../../reports/05_route_hold.rpt

save_block -as ${TOP_MODULE}/routed
write_def ../../results/05_routed.def
