"""Exhaustion of five internal indices and tests with fresh symbols."""
from collections import Counter
from itertools import combinations, product
from random import Random
from construct import require, select


def menus(n, i):
    result = []
    for fixed in range(n):
        if i == fixed:
            continue
        for a, b in combinations([x for x in range(n) if x not in (i, fixed)], 2):
            result.append(((i, fixed, a), (i, fixed, b)))
            result.append(((i, a, fixed), (i, b, fixed)))
    return result


def direct(rows, choices, n):
    """Convert to actual sets. Work with disjoint point names a_i and x_i."""
    t = frozenset(range(n))
    k = len(t)
    owners = [(t - {i}) | {n + i} for i in range(len(rows))]
    reps = [(t - {i, d}) | {n + i, n + y}
            for i, y, d in (row[c] for row, c in zip(rows, choices))]
    for i, q in enumerate(reps):
        require(len(q) == k and len(q & t) == k-2, "wrong replacement")
        for j, r in enumerate(owners):
            require((len(q & r) >= k-1) == (i == j), "privacy")
        for r in reps[:i]:
            require(len(q & r) <= k-2, "contact found")


def main():
    menu = [menus(5, i) for i in range(5)]
    # Normalize owner zero by relabeling 1,...,4 and exchanging the two
    # coordinates globally. Options in a menu are unordered.
    counts = Counter()
    for tail in product(*menu[1:]):
        rows = (menu[0][0],) + tail
        direct(rows, select(rows, counts), 5)
        counts["cases"] += 1
    require(counts["cases"] == 24**4 and counts["theta"] > 0, "core missing")
    print("five owners, normalized assignments", counts["cases"])
    print("five owners, cycle cores", counts["cycle"])
    print("five owners, theta cores", counts["theta"])

    # Also exercise a parallel pair, a theta, disjoint components, trees,
    # and options with symbols outside the owner index set.
    motif = [((0, 1, 2), (0, 1, 3)), ((1, 0, 2), (1, 0, 3)),
             ((2, 0, 1), (2, 0, 3)), ((3, 0, 1), (3, 0, 2))]
    counts.clear()
    rows = [tuple(tuple(i + 4*j for i in a) for a in row)
            for j in range(500) for row in motif]
    select(rows, counts)
    require(counts["theta"] == 500, "disjoint cores")
    print("disjoint theta cores in one selection", counts["theta"])
    rng = Random(719)
    tests = 0
    for n in range(4, 33):
        for _ in range(32):
            rows = []
            for i in range(n-2):
                j, x, y = rng.sample([t for t in range(n) if t != i], 3)
                # n-2 and n-1 can appear in either slot here, but use
                # disjoint alphabets by moving exterior extras upwards.
                def ext(t):
                    return t if t < n-2 else t+2
                if rng.randrange(2):
                    rows.append(((i, ext(j), x), (i, ext(j), y)))
                else:
                    rows.append(((i, ext(x), j), (i, ext(y), j)))
            direct(rows, select(rows), n)
            tests += 1
    print("additional direct set tests", tests)


if __name__ == "__main__":
    main()
