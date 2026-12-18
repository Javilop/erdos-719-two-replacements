"""Independent cover construction and direct finite tests."""
from collections import defaultdict, Counter
from itertools import combinations
from construct import require, conflicts


def key(a):
    return tuple(sorted(a))


def inside(a, b):
    return len(a - b) <= 1


def faces(row):
    return {row - {x} for x in row}


def pair_pay(rows):
    a = sorted(rows, key=key)
    pay = {s & t for s, t in zip(a[::2], a[1::2])}
    if len(a) % 2:
        pay.add(a[-1] - {min(a[-1])})
    return pay


def cover(k, family, packing, hits):
    """Given the maximum-packing hypothesis, construct Section 7's cover."""
    kset = set(packing)
    p = defaultdict(set)
    require(k >= 3 and kset <= family, "packing outside family")
    require(all(len(s) == k for s in family), "uniformity")
    require(all(not inside(s, t) for s, t in combinations(kset, 2)), "packing")
    for s in family - kset:
        owners = [u for u in kset if inside(s, u)]
        require(owners, "packing not maximal")
        if len(owners) == 1:
            p[owners[0]].add(s)
    pay = {}
    groups = {}
    books = {}
    poor = 0
    for u in sorted(kset, key=key):
        alts = p[u]
        require(all(inside(a, b) for a, b in combinations(alts, 2)), "split")
        hd = sorted({min(u - a) for a in alts})
        ends = {min(a - u) for a in alts}
        if len(alts) < 2:
            poor += 1
            hits["poor"] += 1
            pay[u] = faces(u)
        elif len(hd) >= 2:
            require(len(ends) == 1, "top")
            z = u | ends
            if len(hd) == 2:
                hits["two marks"] += 1
                chosen = {u - {d} for d in hd}
                if k >= 4:
                    chosen |= pair_pay([z - {a} for a in u if a not in hd])
                pay[u] = chosen
            else:
                hits["three or more marks"] += 1
                pay[u] = pair_pay([z - {a} for a in z])
        elif len(alts) >= 3:
            hits["long"] += 1
            pay[u] = {u - {hd[0]}}
            books[u] = len(alts)
        else:
            d = hd[0]
            h = u - {d}
            books[u] = 2
            # Find safe omissions independently, using genuine sets.
            unsafe = set()
            partners = {u: frozenset(ends)}
            for b, c in combinations(sorted(h), 2):
                v = (u - {b, c}) | ends
                if v not in kset:
                    continue
                q = {z for z in (b, c) if (v - {d}) | {z} in p[v]}
                unsafe |= q
                partners[v] = frozenset({b, c})
            safe = h - unsafe
            if safe:
                hits["safe double"] += 1
                pay[u] = faces(u) - {u - {min(safe)}}
            else:
                hits["grouped double"] += 1
                g = (d, h | ends)
                require(len(partners)*2 == k+1, "incomplete partition")
                require(g not in groups or groups[g] == partners, "split group")
                groups[g] = partners

    donors = set()
    for (d, j), pairs in groups.items():
        require(all(v in books and v == (j - pair) | {d}
                    for v, pair in pairs.items()), "bad group")
        donor = min(pairs, key=lambda a: (books[a] == 2, key(a)))
        hits["long donor" if books[donor] > 2 else "double donor"] += 1
        donors.add(donor)
        for u in pairs:
            if u != donor and books[u] == 2:
                require(u not in pay, "two payments")
                pay[u] = {u - {x} for x in u - pairs[donor]}
    for u in donors:
        pay[u] = faces(u)
    require(set(pay) == kset, "missing owner")
    chosen = set().union(*pay.values())
    cost = sum(len(a) for a in pay.values())
    require(len(chosen) <= cost <= (k-1)*len(kset)+poor, "budget")
    require(all(len(face) == k-1 for face in chosen), "wrong face size")
    require(all(faces(t) & chosen for t in family), "missed set")
    return chosen


def subsets(a):
    b = sorted(a, key=key)
    for n in range(len(b)+1):
        for c in combinations(b, n):
            yield set(c)


def all_on_small_ground(hits):
    """Test every family containing a normalized maximum packing.
    On k+2 points a packing is a matching of complementary pairs."""
    for k in (3, 4):
        ground = frozenset(range(k+2))
        rows = {ground - set(a) for a in combinations(ground, 2)}
        for m in range(1, (k+2)//2+1):
            pack = {ground - {2*i, 2*i+1} for i in range(m)}
            larger = [set(a) for a in combinations(rows, m+1)
                      if all(not inside(u, v) for u, v in combinations(a, 2))]
            counter = 0
            candidates = {t for t in rows - pack if any(inside(t, u) for u in pack)}
            for extra in subsets(candidates):
                f = extra | pack
                if any(q <= f for q in larger):
                    continue
                cover(k, f, pack, hits)
                counter += 1
            print("direct families, k", k, "packing", m, "cases", counter)

def groups_and_books(hits):
    for k in range(3, 26, 2):
        j = frozenset(range(k+1))
        ground = j | {k+1}
        pairs = [frozenset({a, a+1}) for a in range(0, k+1, 2)]
        packing = {ground - pair for pair in pairs}
        family = {ground - set(a) for a in combinations(ground, 2)}
        cover(k, family, packing, hits)
        # One book with an additional private alternative. Only keep
        # the owners and the books, which partition into packing cliques.
        books = packing | {j - {i} for i in j}
        long = books | {(j - pairs[0]) | {k+2}}
        cover(k, long, packing, hits)
    print("full and long-donor examples", 24)


def clash_tests():
    checked = 0
    for k in range(3, 12):
        # Normalize two owners by relabeling points. Two additional
        # symbols suffice to distinguish equal and distinct external tips.
        t = frozenset(range(k))
        owners = [(t - {i}) | {k+i} for i in (0, 1)]
        options = [[], []]
        for i in (0, 1):
            for d in t - {i}:
                for y in range(4):
                    if i == y:
                        continue
                    p = (owners[i] - {d}) | {k+y}
                    if not inside(p, owners[1-i]):
                        options[i].append(((i, y, d), p))
        for a, u in options[0]:
            for b, v in options[1]:
                require(inside(u, v) == conflicts(a, b), "clash test")
                checked += 1
    print("direct pairwise clash checks", checked)


def main():
    hits = Counter()
    clash_tests()
    all_on_small_ground(hits)
    groups_and_books(hits)
    require(len(hits) == 8 and min(hits.values()) > 0, "missing branch")
    for label, count in sorted(hits.items()):
        print(label, count)


if __name__ == "__main__":
    main()
