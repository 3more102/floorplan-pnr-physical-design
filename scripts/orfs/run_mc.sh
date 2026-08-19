#!/usr/bin/env bash
set -euo pipefail
: "${ORFS_ROOT:?Set ORFS_ROOT to your OpenROAD-flow-scripts checkout}"
FLOW_DIR="$ORFS_ROOT/flow"
CONFIG="$(cd "$(dirname "$0")" && pwd)/config_mc.mk"
make -C "$FLOW_DIR" DESIGN_CONFIG="$CONFIG" "$@"
