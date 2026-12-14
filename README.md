# Minimum Vertex Cover — Fast Exact Graph Kernel

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Samot72/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Samot72/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover size for a batch of up to 64 undirected graphs
(N ≤ 40), pure Python 3.13 standard library, least CPU wins.

A minimum cover is the complement of a maximum independent set, so each
graph is split into connected components and solved as maximum independent
set over int bitmasks: branch on a highest-degree vertex, always take
leaves and isolated vertices, memoise on the remaining mask.

## Run

Reads the batch from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes
one integer per graph to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).
