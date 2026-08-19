source ../../config/icc2_setup.tcl
open_lib $DESIGN_LIB
open_block ${TOP_MODULE}/floorplan

# Create logical PG nets if not already present in the netlist.
if {[sizeof_collection [get_nets -quiet $VDD_NET]] == 0} {create_net -power $VDD_NET}
if {[sizeof_collection [get_nets -quiet $VSS_NET]] == 0} {create_net -ground $VSS_NET}

# Connect standard-cell PG pins by name. Modify pin patterns for your library.
connect_pg_net -net $VDD_NET [get_pins -hierarchical */VDD]
connect_pg_net -net $VSS_NET [get_pins -hierarchical */VSS]

# Portable starter strategy: use library default rail generation where possible.
# For a production block, replace this section with foundry-specific rings,
# straps, via rules, macro PG strategies, and voltage areas.
create_pg_std_cell_conn_pattern std_rail_pat
set_pg_strategy std_rail_strategy -core -pattern {{name: std_rail_pat} {nets: {$VDD_NET $VSS_NET}}}
compile_pg -strategies std_rail_strategy

check_pg_connectivity > ../../reports/02_pg_connectivity.rpt
check_pg_drc > ../../reports/02_pg_drc.rpt
save_block -as ${TOP_MODULE}/powerplan
write_def ../../results/02_powerplan.def
