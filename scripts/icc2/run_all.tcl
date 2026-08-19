# Run from scripts/icc2 using: icc2_shell -f run_all.tcl | tee ../../logs/icc2_run.log
source 00_import.tcl
source 01_floorplan.tcl
source 02_powerplan.tcl
source 03_place_opt.tcl
source 04_cts.tcl
source 05_route.tcl
source 06_signoff.tcl
