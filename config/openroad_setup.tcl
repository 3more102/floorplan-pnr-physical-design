# -----------------------------------------------------------------------------
# USER SETUP FOR OPENROAD + SKY130
# Requires a local Sky130 PDK installation. Set PDK_ROOT in your shell.
# -----------------------------------------------------------------------------
set DESIGN_NAME pnr_demo_top
set TOP_MODULE  pnr_demo_top
set NETLIST_FILE ../../netlist/pnr_demo_top_synth.v
set SDC_FILE     ../../constraints/pnr_demo_top.sdc

if {![info exists ::env(PDK_ROOT)]} {
    puts stderr "ERROR: PDK_ROOT is not set."
    exit 2
}

set PDK_ROOT $::env(PDK_ROOT)
set SKY130A  "$PDK_ROOT/sky130A"

# Common open_pdks paths. Adjust if your installation differs.
set TECH_LEF "$SKY130A/libs.ref/sky130_fd_sc_hd/techlef/sky130_fd_sc_hd__nom.tlef"
set SC_LEF   "$SKY130A/libs.ref/sky130_fd_sc_hd/lef/sky130_fd_sc_hd.lef"
set LIBERTY  "$SKY130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib"

set CORE_UTILIZATION 60
set ASPECT_RATIO 1.0
set CORE_SPACE 10
set SITE unithd
set VDD_NET VPWR
set VSS_NET VGND
