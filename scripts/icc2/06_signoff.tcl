source ../../config/icc2_setup.tcl
open_lib $DESIGN_LIB
open_block ${TOP_MODULE}/routed

# Final design-health reports. Extraction, MCMM, metal fill, DRC/LVS and IR/EM
# require technology-specific signoff setup and tools; they are intentionally
# not faked here.
check_design > ../../reports/06_check_design.rpt
check_routes > ../../reports/06_check_routes.rpt
report_qor > ../../reports/06_qor.rpt
report_area > ../../reports/06_area.rpt
report_utilization > ../../reports/06_utilization.rpt
report_timing -delay_type max -max_paths 50 > ../../reports/06_setup.rpt
report_timing -delay_type min -max_paths 50 > ../../reports/06_hold.rpt

write_verilog -include {all} ../../results/pnr_demo_top_postroute.v
write_def ../../results/pnr_demo_top_postroute.def
write_sdc -output ../../results/pnr_demo_top_postroute.sdc
save_block -as ${TOP_MODULE}/signoff_ready
