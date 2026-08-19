source ../../config/icc2_setup.tcl
file mkdir ../../reports ../../results ../../logs

if {[file exists $DESIGN_LIB]} {
    file delete -force $DESIGN_LIB
}

create_lib $DESIGN_LIB -technology $TECH_FILE -ref_libs $REF_LIBS
read_verilog -top $TOP_MODULE $NETLIST_FILE
current_block $TOP_MODULE
link_block
read_sdc $SDC_FILE

# Preserve a clean imported checkpoint.
save_block -as ${TOP_MODULE}/imported
report_design -all > ../../reports/00_import_design.rpt
report_clocks > ../../reports/00_import_clocks.rpt
