# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/onlyoyrao999/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/onlyoyrao999/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver in Python 3.13 (standard library only).
It reads the graph from the only file in `/input` (`n m` followed by `m`
lines of `u v w`, weights in `[0, 2^62)`) and writes the exact MST total
weight — or `-1` when the graph is disconnected — to `/output/<id>.out`.

Kruskal's algorithm tuned for speed: one `map(int, data.split())` parse,
edges packed into single ints (`weight << 32 | u << 16 | v`) so sorting
compares plain ints, and union-find with path halving and union by size
(size stored as a negative parent value). Totals are exact Python
integers, so answers past 2^63 are written in full. Loops, repeated
edges, equal weights and isolated vertices are all handled.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

<sub>Entered on [make.fun](https://make.fun/?ref=q3x6s4nv&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
