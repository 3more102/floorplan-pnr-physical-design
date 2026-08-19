# Multi-clock physical-design exercise.
# core_clk: 200 MHz; dma_clk: 80 MHz. Domains are asynchronous.
create_clock -name core_clk -period 5.000  [get_ports core_clk]
create_clock -name dma_clk  -period 12.500 [get_ports dma_clk]

set_clock_uncertainty 0.150 [get_clocks core_clk]
set_clock_uncertainty 0.250 [get_clocks dma_clk]
set_clock_transition  0.080 [get_clocks core_clk]
set_clock_transition  0.150 [get_clocks dma_clk]

set_clock_groups -asynchronous \
    -group [get_clocks core_clk] \
    -group [get_clocks dma_clk]

set core_inputs [remove_from_collection [all_inputs] [get_ports {core_clk dma_clk rst_n}]]
set_input_delay  0.750 -clock core_clk $core_inputs
set_input_transition 0.150 $core_inputs
set_output_delay 0.750 -clock core_clk [get_ports {result_valid result dma_done_core}]

# DMA status/data are generated in the DMA domain. In a production design,
# synchronize or constrain each interface according to its protocol.
set_output_delay 1.500 -clock dma_clk [get_ports {dma_busy dma_checksum}]

# Asynchronous reset is excluded from normal data-path timing.
set_false_path -from [get_ports rst_n]
