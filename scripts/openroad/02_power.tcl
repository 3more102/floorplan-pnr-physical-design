source ../../config/openroad_setup.tcl
read_db ../../results/or_01_floorplan.odb
read_sdc $SDC_FILE

# Sky130 HD standard-cell power/bulk connections.
add_global_connection -net $VDD_NET -inst_pattern .* -pin_pattern ^VPWR$ -power
add_global_connection -net $VDD_NET -inst_pattern .* -pin_pattern ^VPB$  -power
add_global_connection -net $VSS_NET -inst_pattern .* -pin_pattern ^VGND$ -ground
add_global_connection -net $VSS_NET -inst_pattern .* -pin_pattern ^VNB$  -ground
global_connect

# Standard-cell row power on met1, with a simple met4/met5 mesh.
# Values follow the scale used by the upstream Sky130 HD OpenROAD flow and are
# intended as a credible starter, not as a substitute for chip-specific IR/EM
# engineering.
set_voltage_domain -name CORE -power $VDD_NET -ground $VSS_NET
define_pdn_grid -name grid -voltage_domains CORE -pins {met5}
add_pdn_stripe -grid grid -layer met1 -width 0.48 -pitch 5.44 -offset 0 -followpins
add_pdn_stripe -grid grid -layer met4 -width 1.60 -pitch 27.14 -offset 13.57
add_pdn_stripe -grid grid -layer met5 -width 1.60 -pitch 27.20 -offset 13.60
add_pdn_connect -grid grid -layers {met1 met4}
add_pdn_connect -grid grid -layers {met4 met5}
pdngen

# Connectivity sanity check at floorplanning stage. This is not IR-drop signoff.
check_power_grid -net $VDD_NET -floorplanning -dont_require_terminals -error_file ../../reports/or_02_vdd_grid_errors.rpt
check_power_grid -net $VSS_NET -floorplanning -dont_require_terminals -error_file ../../reports/or_02_vss_grid_errors.rpt

write_def ../../results/or_02_power.def
write_db ../../results/or_02_power.odb
