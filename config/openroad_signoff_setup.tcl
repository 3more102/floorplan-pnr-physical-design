# -----------------------------------------------------------------------------
# OPTIONAL OPENROAD POST-ROUTE / SIGNOFF-EXTENSION SETTINGS
# -----------------------------------------------------------------------------
# This file deliberately does not guess technology cells or extraction rules.
# Supply process/platform-specific values through environment variables.
#
# Examples:
#   export OPENROAD_ENABLE_ANTENNA_REPAIR=1
#   export OPENROAD_DIODE_CELL='sky130_fd_sc_hd__diode_2'
#   export OPENROAD_FILLER_CELLS='sky130_fd_sc_hd__fill_8 sky130_fd_sc_hd__fill_4 sky130_fd_sc_hd__fill_2 sky130_fd_sc_hd__fill_1'
#   export OPENROAD_RCX_RULES=/qualified/path/to/rcx.rules
#   export OPENROAD_ENABLE_IR=1
#   export OPENROAD_POWER_VOLTAGE=1.80
#
# Verify every cell/rule against the installed PDK/platform. Do not copy values
# blindly from another technology or library release.

proc env_or_default {name default_value} {
    if {[info exists ::env($name)] && $::env($name) ne ""} {
        return $::env($name)
    }
    return $default_value
}

set ENABLE_ANTENNA_REPAIR [env_or_default OPENROAD_ENABLE_ANTENNA_REPAIR 0]
set DIODE_CELL            [env_or_default OPENROAD_DIODE_CELL ""]
set FILLER_CELLS          [env_or_default OPENROAD_FILLER_CELLS ""]
set RCX_RULES             [env_or_default OPENROAD_RCX_RULES ""]
set ENABLE_IR             [env_or_default OPENROAD_ENABLE_IR 0]
set POWER_VOLTAGE         [env_or_default OPENROAD_POWER_VOLTAGE ""]
set VSRC_FILE             [env_or_default OPENROAD_VSRC_FILE ""]
