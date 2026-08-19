source ../../config/openroad_setup.tcl
file mkdir ../../reports ../../results ../../logs

read_lef $TECH_LEF
read_lef $SC_LEF
read_liberty $LIBERTY
read_verilog $NETLIST_FILE
link_design $TOP_MODULE
read_sdc $SDC_FILE

initialize_floorplan \
    -utilization $CORE_UTILIZATION \
    -aspect_ratio $ASPECT_RATIO \
    -core_space $CORE_SPACE \
    -sites $SITE

make_tracks
place_pins -hor_layers met3 -ver_layers met2

report_design_area > ../../reports/or_01_design_area.rpt
write_def ../../results/or_01_floorplan.def
write_db ../../results/or_01_floorplan.odb
