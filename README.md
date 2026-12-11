# MST Blitz — Fast Exact Minimum Spanning Tree Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/permanaraya26-hash/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/permanaraya26-hash/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

**MST Blitz** is an exact minimum-spanning-tree solver in Python 3.13 (standard library only) for the [make.fun Minimum Spanning Tree Blitz bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa): it reads one weighted graph and writes the exact total weight of its minimum spanning tree, or `-1` when the graph is not connected.

## How it works

- **I/O:** reads the single graph from `/input/<id>.in` (found via `os.listdir`, never stdin, never a fixed name) and writes one line — the MST total or `-1` — to `/output/<id>.out`.
- **Algorithm:** Kruskal with an iterative union-find (path halving + union by size), stopping early once `n−1` tree edges are taken. Edges are packed into single integers (`w<<34 | u<<17 | v`) and sorted as ints — about 19% faster than sorting `(w, u, v)` tuples. When the largest weight is ≤ 4096, a counting-sort fast path buckets edges by weight instead (the many-repeated-weights shape).
- **Exactness:** weights are handled as exact Python integers throughout — never floats, never truncated — so answers above 2^63 and weights in the 2^53–2^54 range (where floats lose every other integer) stay exact. Loops and repeated edges are handled; a graph of one vertex answers `0`.

## Verification

- Kit grader (`grade-local`, process driver, Python 3.13.18): **7/7 cases, 100/100 points**, L1 regrade reproduced byte for byte.
- Public examples: ~19–31 ms each; practice test **109 ms** (cap 1500 ms).
- Synthetic large graphs (50,000 vertices / 100,000 edges max, all hidden-test shapes — dense, long chain, star, equal weights, loops + repeats, zeros + giants, disconnected): **118–220 ms** per case, all far inside the 1.05–1.28 s hidden caps. Answers cross-checked against an independent heapq Prim implementation.

## Run it

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
