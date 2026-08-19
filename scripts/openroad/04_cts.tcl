source ../../config/openroad_setup.tcl
read_db ../../results/or_03_placed.odb
read_sdc $SDC_FILE

repair_design
clock_tree_synthesis
report_cts -out_file ../../reports/or_04_cts_summary.rpt
set_propagated_clock [all_clocks]
repair_timing -setup
repair_timing -hold

detailed_placement
estimate_parasitics -placement
report_checks -path_delay max -digits 3 > ../../reports/or_04_cts_setup.rpt
report_checks -path_delay min -digits 3 > ../../reports/or_04_cts_hold.rpt

write_def ../../results/or_04_cts.def
write_db ../../results/or_04_cts.odb
