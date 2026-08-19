# Backend Signoff Checklist

Use this as a completion gate; replace each `NOT_RUN` item only with evidence from the actual tool run.

| Area | Evidence | Status |
|---|---|---|
| Netlist/constraints | final netlist + SDC + unconstrained-path review | NOT_RUN |
| Floorplan | die/core, utilization, macro channels/halos, pin plan | NOT_RUN |
| PG | connectivity + stripe/ring/via review | NOT_RUN |
| Placement | legality + congestion + max transition/cap/fanout | NOT_RUN |
| CTS | skew/latency + clock DRC + clock routing | NOT_RUN |
| Routing | detailed-route DRC + route status | NOT_RUN |
| Antenna | post-route antenna report | NOT_RUN |
| Extraction | qualified RC corner/SPEF | NOT_RUN |
| STA | setup/hold across required modes/corners | NOT_RUN |
| Physical verification | foundry/qualified DRC + LVS | NOT_RUN |
| Density/fill | process-required density/fill checks | NOT_RUN |
| Power integrity | IR/EM with justified sources/activity | NOT_RUN |
| ECO | final post-ECO re-verification | NOT_RUN |
| Stream-out | final GDS/OASIS only after release criteria | NOT_RUN |
