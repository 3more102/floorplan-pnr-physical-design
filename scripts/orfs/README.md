# OpenROAD Flow Scripts integration

This directory provides a current ORFS-style `config.mk` for the larger `backend_soc_top` design.

```bash
export ORFS_ROOT=/path/to/OpenROAD-flow-scripts
./scripts/orfs/run.sh
```

Parameter overrides follow normal GNU Make precedence, for example:

```bash
./scripts/orfs/run.sh CORE_UTILIZATION=50 PLACE_DENSITY=0.58
```

The direct `scripts/openroad/` flow remains useful for learning individual OpenROAD commands. The ORFS integration is the recommended path for a more complete, maintained RTL-to-GDS flow.
