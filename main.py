"""Exact minimum vertex cover size for a batch of small graphs.

Reads the one batch file in the input directory (MAKEFUN_INPUT_DIR, else
/input) and writes one integer per graph to the matching .out file in the
output directory (MAKEFUN_OUTPUT_DIR, else /output).

A minimum vertex cover is the complement of a maximum independent set, so
each graph is solved as maximum independent set over Python int bitmasks:
split into connected components, then branch on a highest-degree vertex
(include it and drop its neighbours, or exclude it), with the leaf rule
(a degree-1 vertex is always taken) and memoisation on the remaining mask.
N <= 40 and T <= 64, so this exact search runs in milliseconds.
"""

import os
from functools import lru_cache


def mis_size(adj, mask):
    """Size of a maximum independent set inside `mask` (adj: neighbour masks)."""

    @lru_cache(maxsize=None)
    def solve(m):
        if not m:
            return 0
        # Pick the vertex of highest degree inside m; note any leaf.
        best_v = -1
        best_deg = -1
        leaf_v = -1
        mm = m
        while mm:
            bit = mm & -mm
            v = bit.bit_length() - 1
            deg = (adj[v] & m).bit_count()
            if deg == 0:
                # Isolated vertex: always taken.
                return 1 + solve(m ^ bit)
            if deg == 1:
                leaf_v = v
            if deg > best_deg:
                best_deg = deg
                best_v = v
            mm ^= bit
        if leaf_v >= 0:
            # Taking a leaf is never worse than taking its neighbour.
            rest = m & ~((1 << leaf_v) | adj[leaf_v])
            return 1 + solve(rest)
        v = best_v
        bit = 1 << v
        take = 1 + solve(m & ~(bit | adj[v]))
        skip = solve(m ^ bit)
        return take if take >= skip else skip

    return solve(mask)


def cover_size(n, adj):
    """Minimum vertex cover size: n minus maximum independent set, per component."""
    remaining = (1 << n) - 1
    # Drop isolated vertices: they are never in a minimum cover.
    mm = remaining
    while mm:
        bit = mm & -mm
        if not adj[bit.bit_length() - 1]:
            remaining ^= bit
        mm ^= bit
    total = 0
    while remaining:
        # Flood one connected component.
        seed = remaining & -remaining
        comp = seed
        frontier = seed
        while frontier:
            bit = frontier & -frontier
            frontier ^= bit
            new = adj[bit.bit_length() - 1] & remaining & ~comp
            comp |= new
            frontier |= new
        total += comp.bit_count() - mis_size(adj, comp)
        remaining &= ~comp
    return total


def solve_batch(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n, m = nums[i], nums[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u, v = nums[i], nums[i + 1]
            i += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(cover_size(n, adj)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve_batch(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write(result)


if __name__ == "__main__":
    main()
