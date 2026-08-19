source ../../config/icc2_setup.tcl
open_lib $DESIGN_LIB
open_block ${TOP_MODULE}/signoff_ready

# Generic ICC2 ECO-closure template. Exact options, signoff extraction and
# foundry checks are release/methodology dependent; adapt to your lab setup.
# Start from a routed/signoff-prep checkpoint, apply approved ECO constraints or
# netlist changes, then re-optimize and re-run all affected verification.

check_design > ../../reports/07_eco_check_design_pre.rpt
report_qor > ../../reports/07_eco_qor_pre.rpt
report_timing -delay_type max -max_paths 50 > ../../reports/07_eco_setup_pre.rpt
report_timing -delay_type min -max_paths 50 > ../../reports/07_eco_hold_pre.rpt

# Route-aware optimization after ECO changes.
route_opt

check_routes > ../../reports/07_eco_check_routes_post.rpt
report_qor > ../../reports/07_eco_qor_post.rpt
report_timing -delay_type max -max_paths 50 > ../../reports/07_eco_setup_post.rpt
report_timing -delay_type min -max_paths 50 > ../../reports/07_eco_hold_post.rpt
save_block -as ${TOP_MODULE}/eco_closed
