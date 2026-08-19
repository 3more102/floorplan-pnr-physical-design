source ../../config/openroad_setup.tcl
read_db ../../results/or_05_routed.odb
read_sdc $SDC_FILE

# Metrics only; do not claim foundry signoff without extracted RC, DRC/LVS,
# MCMM/PVT, IR/EM and other process-required checks.
report_design_area > ../../reports/or_06_area.rpt
report_tns > ../../reports/or_06_tns.rpt
report_wns > ../../reports/or_06_wns.rpt
report_checks -path_delay max -group_count 20 -endpoint_count 20 > ../../reports/or_06_setup.rpt
report_checks -path_delay min -group_count 20 -endpoint_count 20 > ../../reports/or_06_hold.rpt

write_def ../../results/pnr_demo_top_final.def
write_db ../../results/pnr_demo_top_final.odb
