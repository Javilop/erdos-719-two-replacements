"""The orientation algorithm of Sections 3 and 4.

Each input row i gives two ordered triples (i,j,l) of nonnegative ints.
Return 0 or 1 at each row to select one triple. External symbols are
numbered above the owners, with separate sets for the two coordinates.
"""
from collections import defaultdict, deque


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def sign(p):
    i, j, l = p
    return ((i > j) + (i > l) + (j > l)) % 2


def conflicts(p, q):
    i, j, l = p
    return q == (j, i, l) or q == (l, j, i)


def select(rows, stats=None):
    """Peel leaves, then orient paths of each core."""
    incidences = defaultdict(set)
    ends, ans = [], []
    for i, row in enumerate(rows):
        require(len(row) == 2, "two options required")
        p, q = row
        for opt in row:
            require(len(opt) == 3 and len(set(opt)) == 3 and opt[0] == i
                    and all(isinstance(z, int) and z >= 0 for z in opt),
                    "malformed option")
        require((p[1] == q[1]) != (p[2] == q[2]), "incompatible options")
        u, v = tuple(sorted(p)), tuple(sorted(q))
        require(u != v, "loop")
        ends.append((u, v))
        incidences[u].add(i)
        incidences[v].add(i)
        ans.append(None)

    def put(i, vertex):
        require(ans[i] is None, "repeated assignment")
        ans[i] = ends[i].index(vertex)

    def other(i, vertex):
        u, v = ends[i]
        return v if vertex == u else u

    def remove(i):
        u, v = ends[i]
        incidences[u].remove(i)
        incidences[v].remove(i)

    ready = deque(v for v, adj in incidences.items() if len(adj) == 1)
    while ready:
        v = ready.popleft()
        if not incidences[v]:
            continue
        i = next(iter(incidences[v]))
        w = other(i, v)
        put(i, v)
        remove(i)
        if len(incidences[w]) == 1:
            ready.append(w)

    degree = {v: len(adj) for v, adj in incidences.items()}

    def trace(v, i):
        # Record each edge together with its two ends in traversal order.
        trail = []
        while True:
            w = other(i, v)
            trail.append((i, v, w))
            remove(i)
            if degree[w] == 3 or not incidences[w]:
                return trail
            v, i = w, next(iter(incidences[w]))

    for v in incidences:
        if degree[v] != 3 or not incidences[v]:
            continue
        paths = [trace(v, i) for i in sorted(incidences[v])]
        far = {trail[-1][2] for trail in paths}
        require(len(far) == 1 and v not in far, "not a theta")
        signs = [sign(rows[i][ends[i].index(v)])
                 for i in (p[0][0] for p in paths)]
        a, b = next((a, b) for a in range(3) for b in range(a + 1, 3)
                    if signs[a] == signs[b])
        for number, path in enumerate(paths):
            for i, left, right in path:
                put(i, left if number in (a, b) else right)
        if stats is not None:
            stats["theta"] += 1
    for v, adj in incidences.items():
        if adj:
            trail = trace(v, min(adj))
            require(trail[-1][2] == v, "not a cycle")
            for i, _, w in trail:
                put(i, w)
            if stats is not None:
                stats["cycle"] += 1

    require(None not in ans, "incomplete selection")
    chosen = {row[a] for row, a in zip(rows, ans)}
    for i, j, l in chosen:
        require((j, i, l) not in chosen and (l, j, i) not in chosen, "collision")
    return ans
