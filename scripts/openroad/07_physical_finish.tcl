source ../../config/openroad_setup.tcl
source ../../config/openroad_signoff_setup.tcl
read_db ../../results/or_05_routed.odb
read_sdc $SDC_FILE

# Antenna checking is meaningful only if the LEF/technology carries antenna
# rules. Repair belongs after global routing and before detailed routing; the
# optional repair hook is implemented in 05_route.tcl. This stage re-checks.
check_antennas > ../../reports/or_07_antenna.rpt

# Filler cells are technology/library specific. They are inserted only when the
# user supplies a verified master list.
if {$FILLER_CELLS ne ""} {
    puts "INFO: inserting user-supplied filler masters: $FILLER_CELLS"
    filler_placement -verbose $FILLER_CELLS
} else {
    puts "INFO: OPENROAD_FILLER_CELLS not set; filler placement skipped."
}

check_placement -verbose -report_file_name ../../reports/or_07_placement.json
report_route_status > ../../reports/or_07_route_status.rpt

write_def ../../results/or_07_finished.def
write_db ../../results/or_07_finished.odb
