# 100 MHz advanced backend SoC timing constraints.
create_clock -name core_clk -period 10.000 [get_ports clk]
set_clock_uncertainty 0.200 [get_clocks core_clk]
set_clock_transition 0.100 [get_clocks core_clk]

set_input_delay  1.000 -clock core_clk [remove_from_collection [all_inputs] [get_ports clk]]
set_output_delay 1.000 -clock core_clk [all_outputs]

# Conservative generic I/O electrical assumptions; replace with interface-specific values.
set_input_transition 0.200 [remove_from_collection [all_inputs] [get_ports clk]]
