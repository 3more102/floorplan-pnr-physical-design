# Inactive DFT architecture example.
# Requires scan-compatible replacement cells in the loaded technology library.
# Do not source this in the default flow.
if {![info exists ::env(ENABLE_DFT_EXAMPLE)] || $::env(ENABLE_DFT_EXAMPLE) ne "1"} {
    puts "INFO: DFT example disabled. Set ENABLE_DFT_EXAMPLE=1 only with a compatible library."
    return
}

set_dft_config -max_length 64 -max_chains 4 -clock_mixing no_mix
report_dft_config
scan_replace
# Global placement must be run after scan_replace and before the following steps.
# report_dft_plan -verbose
# execute_dft_plan
# scan_opt is intentionally not called: current OpenROAD documentation marks it as a no-op.
