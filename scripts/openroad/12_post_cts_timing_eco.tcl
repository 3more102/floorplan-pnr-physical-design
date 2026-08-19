# Post-CTS timing repair helper. Source after CTS with propagated clocks.
# This mutates the design, so use on a checkpoint/branch and compare QoR before/after.
set setup_margin [expr {[info exists ::env(SETUP_SLACK_MARGIN)] ? $::env(SETUP_SLACK_MARGIN) : 0.05}]
set hold_margin  [expr {[info exists ::env(HOLD_SLACK_MARGIN)]  ? $::env(HOLD_SLACK_MARGIN)  : 0.05}]

puts "INFO: pre-ECO timing"
report_wns -max
report_tns -max
report_wns -min
report_tns -min

repair_timing -setup -slack_margin $setup_margin
repair_timing -hold  -slack_margin $hold_margin

detailed_placement
check_placement -verbose

puts "INFO: post-ECO timing"
report_wns -max
report_tns -max
report_wns -min
report_tns -min

write_db ../../results/12_post_cts_timing_eco.odb
