source ../../config/openroad_setup.tcl
read_db ../../results/or_02_power.odb
read_sdc $SDC_FILE

global_placement -density 0.62
estimate_parasitics -placement
report_checks -path_delay max -fields {slew cap input_pins} -digits 3 > ../../reports/or_03_place_setup.rpt

detailed_placement
check_placement -verbose > ../../reports/or_03_check_placement.rpt

write_def ../../results/or_03_placed.def
write_db ../../results/or_03_placed.odb
