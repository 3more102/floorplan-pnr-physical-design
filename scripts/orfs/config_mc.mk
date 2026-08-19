# Multi-clock OpenROAD Flow Scripts profile.
export PLATFORM ?= sky130hd
export DESIGN_NAME ?= backend_soc_mc_top
export PROJECT_ROOT ?= $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../..)

export VERILOG_FILES = \
  $(PROJECT_ROOT)/rtl/advanced/backend_compute_tile.sv \
  $(PROJECT_ROOT)/rtl/advanced/backend_dma.sv \
  $(PROJECT_ROOT)/rtl/advanced/cdc_pulse_sync.sv \
  $(PROJECT_ROOT)/rtl/advanced/backend_soc_mc_top.sv

export SDC_FILE = $(PROJECT_ROOT)/constraints/backend_soc_mc_top.sdc
export CORE_UTILIZATION ?= 58
export CORE_ASPECT_RATIO ?= 1.0
export CORE_MARGIN ?= 5
export PLACE_DENSITY ?= 0.64
export GPL_TIMING_DRIVEN ?= 1
export GPL_ROUTABILITY_DRIVEN ?= 1
export ENABLE_PLACE_REPAIR_TIMING ?= 1
export REPORT_CLOCK_SKEW ?= 1
export TNS_END_PERCENT ?= 100
