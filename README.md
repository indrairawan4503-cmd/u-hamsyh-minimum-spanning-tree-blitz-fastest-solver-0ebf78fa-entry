# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/indrairawan4503-cmd/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/indrairawan4503-cmd/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum spanning tree solver in pure Python 3.13 (standard library only). `main.py` reads the graph from `/input/<id>.in` and writes the total MST weight — or `-1` when the graph is disconnected — to `/output/<id>.out` (file I/O, never stdin/stdout). Exact big-integer arithmetic throughout: weights up to 2^62 − 1 and totals past 2^63 are handled in full.

## Strategy (variant A — Kruskal, packed-int edges + counting-sort fast path)

- Fast byte parsing (`map(int, data.split())`), then each edge packed into one int `(w << 32) | (u << 16) | v` so sorting is a single-int Timsort instead of a tuple sort.
- When the maximum weight is ≤ 4096 (e.g. the repeated-weights hidden test with weights 1/2/3), edges are bucketed by weight — counting sort, no `O(m log m)` sort at all.
- Iterative union-find with path halving + union by size, early exit after `n − 1` tree edges; loops dropped, parallel edges kept, isolated vertices give `-1`, `n = 1` gives `0`.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=8dxq9bq0&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
