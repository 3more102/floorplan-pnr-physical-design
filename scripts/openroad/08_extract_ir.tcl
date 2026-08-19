source ../../config/openroad_setup.tcl
source ../../config/openroad_signoff_setup.tcl
read_db ../../results/or_07_finished.odb
read_sdc $SDC_FILE

# OpenRCX extraction requires a process/corner-specific extraction-rules file.
# If it is absent, keep the flow honest and skip extracted-RC reporting.
if {$RCX_RULES ne ""} {
    if {![file exists $RCX_RULES]} {
        puts stderr "ERROR: OPENROAD_RCX_RULES points to a missing file: $RCX_RULES"
        exit 3
    }
    puts "INFO: extracting parasitics with: $RCX_RULES"
    set_extraction_rules_file $RCX_RULES
    extract_parasitics
    write_spef ../../results/pnr_demo_top_extracted.spef
    report_tns > ../../reports/or_08_extracted_tns.rpt
    report_wns > ../../reports/or_08_extracted_wns.rpt
    report_checks -path_delay max -group_count 20 -endpoint_count 20 > ../../reports/or_08_extracted_setup.rpt
    report_checks -path_delay min -group_count 20 -endpoint_count 20 > ../../reports/or_08_extracted_hold.rpt
} else {
    puts "INFO: OPENROAD_RCX_RULES not set; extracted-RC analysis skipped."
}

# Static IR/EM analysis is optional because credible results require a valid
# power grid, source model and realistic power/activity assumptions.
if {$ENABLE_IR} {
    if {$POWER_VOLTAGE ne ""} {
        set_pdnsim_net_voltage -net $VDD_NET -voltage $POWER_VOLTAGE
    }

    check_power_grid -net $VDD_NET -error_file ../../reports/or_08_power_grid_errors.rpt

    if {$VSRC_FILE ne ""} {
        if {![file exists $VSRC_FILE]} {
            puts stderr "ERROR: OPENROAD_VSRC_FILE points to a missing file: $VSRC_FILE"
            exit 4
        }
        analyze_power_grid -net $VDD_NET \
            -vsrc $VSRC_FILE \
            -voltage_file ../../reports/or_08_ir_voltage.rpt \
            -error_file ../../reports/or_08_ir_errors.rpt \
            -enable_em -em_outfile ../../reports/or_08_em_segments.rpt \
            > ../../reports/or_08_ir_summary.rpt
    } else {
        analyze_power_grid -net $VDD_NET \
            -source_type FULL \
            -voltage_file ../../reports/or_08_ir_voltage.rpt \
            -error_file ../../reports/or_08_ir_errors.rpt \
            -enable_em -em_outfile ../../reports/or_08_em_segments.rpt \
            > ../../reports/or_08_ir_summary.rpt
    }
} else {
    puts "INFO: OPENROAD_ENABLE_IR is 0; PDNSim IR/EM analysis skipped."
}

write_db ../../results/or_08_analyzed.odb
