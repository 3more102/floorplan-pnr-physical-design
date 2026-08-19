#!/usr/bin/env bash
set -euo pipefail
: "${PDK_ROOT:?Set PDK_ROOT to your open_pdks root containing sky130A}"
LIB="$PDK_ROOT/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib"
yosys -DLIBERTY="$LIB" -s 00_synth.ys | tee ../../logs/yosys.log
