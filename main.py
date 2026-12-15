import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Pack each edge into one int: weight in the high bits, then the two
    # endpoints (each < 50000 < 2**16). Sorting plain ints is markedly
    # faster than sorting (weight, u, v) tuples, and the weight is
    # recovered with a shift only for edges that join the tree.
    edges = [(w << 32) | (u << 16) | v
             for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
    del nums
    # Union-find with the component size stored negated at the root,
    # so one list serves as both parent and size.
    parent = [-1] * n
    need = n - 1
    taken = 0
    total = 0
    if m > 4 * n:
        # Dense graph: heapify is O(m) and Kruskal stops after n-1
        # unions, long before popping most edges.
        from heapq import heapify, heappop
        heapify(edges)
        stream = iter(lambda: heappop(edges) if edges else None, None)
    else:
        edges.sort()
        stream = edges
    for e in stream:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] >= 0:
            p = parent[ru]
            if parent[p] >= 0:
                parent[ru] = parent[p]
            ru = p
        rv = v
        while parent[rv] >= 0:
            p = parent[rv]
            if parent[p] >= 0:
                parent[rv] = parent[p]
            rv = p
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += e >> 32
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = ""
    for entry in os.listdir(inp):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(inp, name), "rb") as f:
        answer = solve(f.read())
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name[:-3] + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


main()
