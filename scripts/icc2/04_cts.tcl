source ../../config/icc2_setup.tcl
open_lib $DESIGN_LIB
open_block ${TOP_MODULE}/placed

# Build/optimize the clock network. Add explicit NDRs and clock-cell lists for
# a foundry-quality flow.
clock_opt

report_clock_qor > ../../reports/04_clock_qor.rpt
report_clock_timing -type skew > ../../reports/04_clock_skew.rpt
report_timing -delay_type max -max_paths 20 > ../../reports/04_postcts_setup.rpt
report_timing -delay_type min -max_paths 20 > ../../reports/04_postcts_hold.rpt

save_block -as ${TOP_MODULE}/cts
write_def ../../results/04_cts.def
