source ../../config/openroad_setup.tcl
file mkdir ../../reports ../../results ../../logs

# Use the most advanced available checkpoint. This stage is read-only reporting.
set candidates {
    ../../results/or_08_analyzed.odb
    ../../results/or_07_finished.odb
    ../../results/or_05_routed.odb
    ../../results/or_04_cts.odb
}
set db_file ""
foreach candidate $candidates {
    if {[file exists $candidate]} {
        set db_file $candidate
        break
    }
}
if {$db_file eq ""} {
    puts stderr "ERROR: no CTS-or-later OpenROAD checkpoint found. Run PnR first."
    exit 2
}

puts "INFO: debug reporting from $db_file"
read_db $db_file
read_sdc $SDC_FILE
set_propagated_clock [all_clocks]

# CTS structure metrics are provided by OpenROAD's report_cts command.
report_cts -out_file ../../reports/or_09_cts_summary.rpt

# Timing triage evidence. These are raw reports; Python tooling below summarizes
# them without inventing missing values.
report_wns > ../../reports/or_09_wns.rpt
report_tns > ../../reports/or_09_tns.rpt
report_checks -path_delay max -group_count 50 -endpoint_count 50 -fields {slew cap input_pins} -digits 4 > ../../reports/or_09_setup_paths.rpt
report_checks -path_delay min -group_count 50 -endpoint_count 50 -fields {slew cap input_pins} -digits 4 > ../../reports/or_09_hold_paths.rpt

# Structural health useful during closure/debug.
report_design_area > ../../reports/or_09_area.rpt
report_floating_nets -verbose > ../../reports/or_09_floating_nets.rpt
report_overdriven_nets -verbose > ../../reports/or_09_overdriven_nets.rpt
report_route_status > ../../reports/or_09_route_status.rpt

puts "INFO: debug reports written under ../../reports/or_09_*"
