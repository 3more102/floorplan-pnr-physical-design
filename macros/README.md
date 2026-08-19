# Hard-macro / SRAM extension

The default project is deliberately runnable without proprietary SRAM views. For a true macro-floorplanning exercise, add legal memory macros from your chosen PDK/library and provide all views required by your flow:

- logical timing model (`.lib`/compiled equivalent),
- physical abstract (`.lef` or NDM physical view),
- functional/black-box Verilog model,
- GDS/OASIS only when licensed and required for final physical verification.

Then replace inferred register-file/scratchpad storage with macro instances and perform macro placement before standard-cell placement. Do not publish foundry or licensed macro views in a public repository unless their license explicitly permits redistribution.
