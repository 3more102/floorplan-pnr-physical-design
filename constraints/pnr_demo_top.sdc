# Primary clock: 100 MHz target
create_clock -name core_clk -period 10.000 [get_ports clk]

# Conservative external timing budgets
set_input_delay  1.000 -clock core_clk [remove_from_collection [all_inputs] [get_ports clk]]
set_output_delay 1.000 -clock core_clk [all_outputs]

# Clock quality assumptions
set_clock_uncertainty 0.150 [get_clocks core_clk]
set_clock_transition  0.100 [get_clocks core_clk]

# Basic I/O electrical assumptions. Adjust library-cell names for your PDK if needed.
set_max_transition 0.500 [current_design]
set_max_fanout 16 [current_design]

# Asynchronous reset is excluded from normal setup/hold timing.
set_false_path -from [get_ports rst_n]
