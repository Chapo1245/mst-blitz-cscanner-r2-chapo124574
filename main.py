"""Exact MST solver: C-scanner parsing, index-sorted Kruskal.

Reads the single graph in /input/<id>.in and writes the exact minimum
spanning tree total (or -1 when disconnected) to /output/<id>.out.
Standard library only.
"""

import os

try:
    from _json import make_scanner

    class _ScannerContext:
        object_hook = None
        parse_int = int
        parse_float = float
        parse_constant = float
        strict = True
        object_pairs_hook = None
        memo = {}

    _scan = make_scanner(_ScannerContext())

    def _parse(data):
        text = data.decode()
        return _scan("[" + text.replace(" ", ",").replace("\n", ",") + "0]", 0)[0]

except ImportError:  # pragma: no cover - _json ships with CPython
    from json import loads

    def _parse(data):
        return loads(b"[" + data.replace(b" ", b",").replace(b"\n", b",") + b"0]")


def solve(data):
    ints = _parse(data)
    n = ints[0]
    m = ints[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    end = 2 + 3 * m
    starts = ints[2:end:3]
    ends = ints[3:end:3]
    weights = ints[4:end:3]
    order = list(range(m))
    order.sort(key=weights.__getitem__)
    # Single-list union-find: parent[root] is the negated component size,
    # parent[other] is the next vertex towards the root.
    parent = [-1] * n
    need = n - 1
    total = 0
    taken = 0
    for i in order:
        u = starts[i]
        v = ends[i]
        pu = parent[u]
        # Same non-root parent means same component: skip both finds.
        if pu >= 0 and pu == parent[v]:
            continue
        ru = u
        while parent[ru] >= 0:
            grand = parent[parent[ru]]
            if grand >= 0:
                parent[ru] = grand
            ru = parent[ru]
        rv = v
        while parent[rv] >= 0:
            grand = parent[parent[rv]]
            if grand >= 0:
                parent[rv] = grand
            rv = parent[rv]
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += weights[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        answer = solve(handle.read())
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
