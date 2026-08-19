# DFT/SCAN PHYSICAL-DESIGN OVERLAY -- EXAMPLE ONLY
# Apply only after the synthesized netlist actually contains the named scan
# controls/ports. Rename patterns to match your DFT tool output.
#
# Typical functional-mode assumptions during PnR/STA:
# set_case_analysis 0 [get_ports scan_enable]
# set_false_path -from [get_ports scan_in*]
# set_false_path -to   [get_ports scan_out*]
#
# For shift-mode STA, create a separate scenario/mode instead of weakening the
# functional constraints. Define the scan clock and I/O delays from the real
# test protocol and tester interface.
