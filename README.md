# makefun-shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reyhanajasi/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reyhanajasi/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest-path solver in Python 3.13 (standard library only), built for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins" ($2). Queries are grouped by source and one Dijkstra run serves every query sharing a source, stopping as soon as all of that source's distinct targets are settled. Distances are exact Python integers, so answers past 2^53 stay exact. The priority queue adapts to the input: a bucket queue (nodes grouped by exact distance, a heap over the distinct distances only) for small weights on denser graphs, a binary heap of packed `(distance << shift) | node` integers otherwise, and plain `(distance, node)` tuples for sparse graphs with huge weights where packed keys would grow wide. With many sources the distance list is reused and only touched nodes are reset. The solver is deterministic: identical input always produces byte-identical output.

## Run it

```sh
python3 main.py
```

Reads the single input file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes answers to `/output/<stem>.out` (or `$MAKEFUN_OUTPUT_DIR`). Input: `N M Q`, then `M` lines of `u v w` (directed edge, `0 <= w <= 10^12`), then `Q` lines of `s t`. Output: one exact distance per query in input order, or `-1` when the target is unreachable.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
