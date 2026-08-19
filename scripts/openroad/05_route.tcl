source ../../config/openroad_setup.tcl
source ../../config/openroad_signoff_setup.tcl
read_db ../../results/or_04_cts.odb
read_sdc $SDC_FILE

global_route -congestion_report_file ../../reports/or_05_congestion.rpt

# Antenna repair must occur before filler placement and before detailed routing.
# It is opt-in because diode masters and antenna rules are technology-specific.
if {$ENABLE_ANTENNA_REPAIR} {
    if {$DIODE_CELL ne ""} {
        repair_antennas $DIODE_CELL -iterations 2
    } else {
        repair_antennas -iterations 2
    }
}

estimate_parasitics -global_routing
repair_timing -setup
repair_timing -hold

detailed_route -output_drc ../../reports/or_05_drc.rpt

report_route_status > ../../reports/or_05_route_status.rpt
report_wire_length -detailed_route -summary -file ../../reports/or_05_wirelength.csv
report_checks -path_delay max -digits 3 > ../../reports/or_05_route_setup.rpt
report_checks -path_delay min -digits 3 > ../../reports/or_05_route_hold.rpt

write_def ../../results/or_05_routed.def
write_db ../../results/or_05_routed.odb
write_verilog ../../results/pnr_demo_top_openroad_postroute.v
