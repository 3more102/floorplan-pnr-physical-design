# Common project configuration
set DESIGN_NAME       pnr_demo_top
set TOP_MODULE        pnr_demo_top
set RTL_FILE          ../../rtl/pnr_demo_top.sv
set NETLIST_FILE      ../../netlist/pnr_demo_top_synth.v
set SDC_FILE          ../../constraints/pnr_demo_top.sdc

# Floorplan targets
set CORE_UTILIZATION  0.60
set ASPECT_RATIO      1.00
set CORE_MARGIN       10
set PLACE_DENSITY     0.62

# Power nets
set VDD_NET VDD
set VSS_NET VSS

# Report/result locations, relative to scripts directories
set REPORT_DIR ../../reports
set RESULT_DIR ../../results
set LOG_DIR    ../../logs
