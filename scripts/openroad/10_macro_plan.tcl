# Macro-planning hook.
# Modes:
#   manual : source generated explicit placements
#   auto   : run Hier-RTLMP
#   none   : do nothing (default)
set mode [expr {[info exists ::env(MACRO_PLAN_MODE)] ? $::env(MACRO_PLAN_MODE) : "none"}]

if {$mode eq "manual"} {
    set plan "macro_placement.generated.tcl"
    if {![file exists $plan]} {
        puts stderr "ERROR: $plan missing. Run: make macro-plan"
        exit 2
    }
    source $plan
} elseif {$mode eq "auto"} {
    set halo [expr {[info exists ::env(RTLMP_HALO)] ? $::env(RTLMP_HALO) : 5.0}]
    set_macro_base_halo $halo $halo
    rtl_macro_placer \
        -target_util 0.55 \
        -min_ar 0.33 \
        -report_directory ../../reports/rtlmp \
        -write_macro_placement ../../reports/rtlmp_macro_placement.tcl
    block_macro_channels
} elseif {$mode eq "none"} {
    puts "INFO: MACRO_PLAN_MODE=none; macro placement hook skipped."
} else {
    puts stderr "ERROR: unsupported MACRO_PLAN_MODE '$mode' (use none/manual/auto)"
    exit 2
}
