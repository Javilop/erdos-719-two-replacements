"""A sharp example for the selection lemma, with negative controls."""
from itertools import combinations, product
from construct import require, select, conflicts


def verify_five(options, n=5):
    """Use actual sets. Symbols x_j are n+j. T consists of 1,...,n."""
    require(len(options) == 5 and n >= 5, "shape")
    t = frozenset(range(1, n+1))
    owners = [(t - {i}) | {n+i} for i in range(1, 6)]
    def touch(a, b):
        return len(a & b) >= n-1
    require(all(not touch(a, b) for a, b in combinations(owners, 2)), "packing")
    private = []
    for i, menu in enumerate(options, 1):
        require(len(menu) == (1 if i == 3 else 2), "menu shape")
        pp = []
        for j, l in menu:
            require(1 <= j <= 5 and 1 <= l <= 5, "range")
            p = (t - {i, l}) | {n+i, n+j}
            require(len(p) == n and not touch(p, t), "not an option")
            require(all(touch(p, u) == (a == i)
                        for a, u in enumerate(owners, 1)), "not private")
            pp.append(p)
        require(len(pp) == len(set(pp)), "duplicate")
        require(all(touch(p, q) for p, q in combinations(pp, 2)), "split")
        private.append(pp)
    count = 0
    for family in product(*private):
        count += 1
        require(any(touch(p, q) for p, q in combinations(family, 2)), "augmentable")
    return count


def main():
    menus = [[(2, 3), (2, 4)], [(3, 1), (5, 1)], [(2, 1)],
             [(2, 1), (5, 1)], [(2, 1), (4, 1)]]
    print("five-owner obstruction, selections checked", verify_five(menus))
    for k in (6, 9, 17, 100):
        require(verify_five(menus, k) == 16, "lift")
    print("common-core lifts", 4)
    bad = [[], [[(2, 3)]] * 5]
    for i, menu in enumerate(menus):
        changed = [list(v) for v in menus]
        changed[i][0] = (i+1, 2)
        bad.append(changed)
    for i in [0, 1, 3, 4]:
        changed = [list(v) for v in menus]
        changed[i][0] = changed[i][1]
        bad.append(changed)
    rejected = 0
    for candidate in bad:
        try:
            verify_five(candidate)
        except ValueError:
            rejected += 1
            continue
        raise RuntimeError("tampered example accepted")
    print("tampered five-owner tables rejected", rejected)
    bad = [[(0, 1, 2)], [(0, 1, 2), (0, 1, 2)], [(0, 1, 2), (0, 3, 4)],
           [(0, 1, 2), (0, 2, 1)], [(0, 1, 2), (1, 1, 3)],
           [(0, 1, 2), (0, 1, 0)], [(0, 1, 2), (0, 1, -3)]]
    for row in bad:
        try:
            select([row])
        except ValueError:
            continue
        raise RuntimeError("bad input accepted")
    print("malformed two-option menus rejected", len(bad))
    p = (0, 1, 2)
    require(conflicts(p, (1, 0, 2)) and conflicts(p, (2, 1, 0))
            and not conflicts(p, (1, 2, 0)), "transpositions")


if __name__ == "__main__":
    main()
