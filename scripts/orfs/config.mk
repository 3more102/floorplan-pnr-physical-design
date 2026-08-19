# OpenROAD Flow Scripts (ORFS) integration profile.
# Copy/symlink this project under an ORFS checkout or override PROJECT_ROOT.
export PLATFORM ?= sky130hd
export DESIGN_NAME ?= backend_soc_top
export PROJECT_ROOT ?= $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../..)

export VERILOG_FILES = \
  $(PROJECT_ROOT)/rtl/advanced/backend_compute_tile.sv \
  $(PROJECT_ROOT)/rtl/advanced/backend_dma.sv \
  $(PROJECT_ROOT)/rtl/advanced/backend_soc_top.sv

export SDC_FILE = $(PROJECT_ROOT)/constraints/backend_soc_top.sdc

export CORE_UTILIZATION ?= 55
export CORE_ASPECT_RATIO ?= 1.0
export CORE_MARGIN ?= 5
export PLACE_DENSITY ?= 0.62
export TNS_END_PERCENT ?= 100
