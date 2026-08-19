# Floorplan Experiments

## Utilization sweep

Use `experiments/utilization_sweep.sh` after generating the synthesized Sky130 netlist.

It evaluates nominal core utilizations of:

- 50%
- 55%
- 60%
- 65%
- 70%

For each run compare:

- die/core area
- placement density
- congestion/route status
- route DRC count
- setup WNS/TNS
- hold slack
- total wirelength if reported
- runtime

## Expected engineering tradeoff

Lower utilization generally gives the implementation more whitespace for placement, buffers and routing, but increases block area and can increase interconnect distance. Higher utilization reduces area but can make congestion, legalization and timing closure harder. The correct point must be determined from actual tool results for the chosen design and PDK.

## Report table

| Utilization | Area | Setup WNS | TNS | Hold | DRC | Route Status | Notes |
|---:|---:|---:|---:|---:|---:|---|---|
| 50% | | | | | | | |
| 55% | | | | | | | |
| 60% | | | | | | | |
| 65% | | | | | | | |
| 70% | | | | | | | |

Do not fill values until the corresponding EDA run has completed successfully.
