# Optional IO pin planning recipe for backend_soc_mc_top or similar blocks.
# Source this only after floorplan initialization and after verifying layer names.
# The default Sky130 HD routing layer examples below are intentionally overrideable.
set PIN_H_LAYER [expr {[info exists ::env(PIN_H_LAYER)] ? $::env(PIN_H_LAYER) : "met3"}]
set PIN_V_LAYER [expr {[info exists ::env(PIN_V_LAYER)] ? $::env(PIN_V_LAYER) : "met2"}]

clear_io_pin_constraints

# Keep clocks/reset together and away from wide data buses.
set clock_reset_pins [get_ports -quiet {core_clk dma_clk rst_n}]
if {[llength $clock_reset_pins] > 0} {
    set_io_pin_constraint -pin_names $clock_reset_pins -region left:* -group -order
}

set input_bus [get_ports -quiet {job_valid job_tile* job_op* job_a* job_b* job_dst* dma_start_core dma_length*}]
if {[llength $input_bus] > 0} {
    set_io_pin_constraint -pin_names $input_bus -region bottom:* -group -order
}

set output_bus [get_ports -quiet {result_valid result* dma_busy dma_done_core dma_checksum*}]
if {[llength $output_bus] > 0} {
    set_io_pin_constraint -pin_names $output_bus -region top:* -group -order
}

place_pins \
    -hor_layers $PIN_H_LAYER \
    -ver_layers $PIN_V_LAYER \
    -corner_avoidance 5 \
    -min_distance 2

write_pin_placement ../../reports/pin_placement.tcl
