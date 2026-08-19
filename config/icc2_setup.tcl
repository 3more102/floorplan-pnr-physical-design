# -----------------------------------------------------------------------------
# USER SETUP FOR SYNOPSYS ICC2
# Edit these paths before running.
# -----------------------------------------------------------------------------
set DESIGN_NAME pnr_demo_top
set TOP_MODULE  pnr_demo_top

# Gate-level netlist from Design Compiler or another synthesizer.
set NETLIST_FILE ../../netlist/pnr_demo_top_synth.v
set SDC_FILE     ../../constraints/pnr_demo_top.sdc

# Technology / reference library examples.
# Point these to your actual NDM technology and standard-cell reference libs.
set TECH_FILE    /path/to/technology.tf
set REF_LIBS     [list /path/to/standard_cell.ndm]

# Optional: if you already created a design library, use its path here.
set DESIGN_LIB   ../../results/pnr_demo_top.dlib

set VDD_NET VDD
set VSS_NET VSS
set CORE_UTILIZATION 0.60
set CORE_OFFSET 10
