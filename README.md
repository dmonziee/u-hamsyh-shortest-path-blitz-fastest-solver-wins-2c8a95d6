# Shortest Path Blitz — Exact Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dmonziee/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dmonziee/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

An exact single-source shortest path solver in Python 3.13 (standard
library only), built for the [make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
Shortest Path Blitz bounty. It reads one case from `/input/<id>.in` and
writes one exact distance (or -1) per query to `/output/<id>.out`.

Queries are grouped by source so each distinct source costs one Dijkstra
run, which stops as soon as every asked target is settled. Sources with
a single target use a bidirectional search when there are enough of them
to repay building the reversed graph. Distances are Python integers, so
totals past 2**53 stay exact.

## License

MIT — see [LICENSE](LICENSE).
