"""Exact minimum spanning tree solver.

Reads the only file in /input, writes the MST total weight (or -1 when
the graph is disconnected) to the matching file in /output.

Kruskal's algorithm tuned for speed:
- ints parsed in one C-accelerated map(int, data.split()) pass;
- each edge packed into a single int (weight << 32 | u << 16 | v;
  u, v < 50000 < 2**16), so sorting compares plain ints;
- union-find with path halving and union by size, the size stored as
  a negative value in the parent array itself;
- stops as soon as n - 1 tree edges are taken.
Weights and totals are exact Python integers (answers may exceed 2**63).
"""
import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n <= 1:
        return 0
    if nums[1] < n - 1:
        return -1
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])]
    edges.sort()

    parent = [-1] * n  # parent[root] = -size of its tree
    total = 0
    need = n - 1

    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        if u == v:
            continue
        ru = u
        while parent[ru] >= 0:
            p = parent[ru]
            gp = parent[p]
            if gp >= 0:
                parent[ru] = gp
            ru = p
        rv = v
        while parent[rv] >= 0:
            p = parent[rv]
            gp = parent[p]
            if gp >= 0:
                parent[rv] = gp
            rv = p
        if ru == rv:
            continue
        if parent[ru] > parent[rv]:
            ru, rv = rv, ru
        parent[ru] += parent[rv]
        parent[rv] = ru
        total += e >> 32
        need -= 1
        if not need:
            return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
