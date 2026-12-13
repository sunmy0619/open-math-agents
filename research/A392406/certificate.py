"""OEIS A392406.  Finite certificate for the maximum and all equality cases.

Python 3.10+, standard library only.  Run with: python certificate.py
The universal reductions and the counted endpoint are explained in README.md.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, groupby


def encode(word):
    return tuple(len(list(g)) for _, g in groupby(word))


# Part I. A row (i, s) stands for a value R(P+s), where P is unknown but
# common and nonempty. Rows with adjacent indices must have distinct values.
def compatible(rows, lower):
    """Necessary tests only. The last letter of P is at least lower."""
    equal = defaultdict(set)
    powers = defaultdict(list)
    children = defaultdict(list)
    for i, s in rows:
        lengths = encode(s)
        # A certifiably fresh first letter cannot merge into the prefix.
        key = (True, lengths) if s and s[0] < lower else (False, s)
        if i - 1 in equal[key] or i + 1 in equal[key]:
            return False
        equal[key].add(i)
        if not s:
            continue
        if len(lengths) == 1:
            powers[s[0]].append((i, lengths[0]))
        # One encoding removes the first run into the common prefix.
        children[s[0], lengths[0]].append((i, lengths[1:]))

    # Along P + a^t, t > 0, there is at most one exceptional t.
    for pairs in powers.values():
        possible = None
        for (i, t), (j, u) in combinations(pairs, 2):
            if abs(i - j) == 1:
                possible = {t, u} if possible is None else possible & {t, u}
                if not possible:
                    return False
    return all(compatible(group, k)
               for (_, k), group in children.items() if len(group) > 1)


def admissible(w):
    # X_i = R(P + w[:i]). If the next choice is 2, appending 1 preserves X_i.
    rows = [(i, w[:i]) for i in range(len(w) + 1)]
    rows += [(i, w[:i] + (1,)) for i, a in enumerate(w) if a == 2]
    return compatible(rows, 1)


def binary_bound():
    layer = {()}
    bound = 0
    counts = [1]
    for _ in range(20):
        layer = {v for w in layer for a in (1, 2) for v in (w + (a,),)
                 if v[1:] in layer and admissible(v)}
        counts.append(len(layer))
        if not layer:
            print("Survivors for lengths 0..20:", *counts)
            print("Universal binary weight bound:", bound)
            return bound
        bound = max(bound, max(map(sum, layer)))
    raise AssertionError("No finite bound certified")


# Part II. This part works with the actual entries of D, including large ones.
@lru_cache(maxsize=32768)
def resistance(word):
    return 0 if len(word) == 1 else 1 + resistance(encode(word))


def runs_after(d):
    """All finite new run lengths from a boundary. Excludes the infinite run."""
    result = []
    while True:
        now = resistance(d)
        other = 2 if d[-1] == 1 else d[-1]
        if resistance(d + (1,)) != now:
            chosen = 1
        elif resistance(d + (other,)) != now:
            chosen = other
        else:
            return tuple(result)
        result.append(chosen)
        d += (chosen,)


def target(n):
    if n <= 5:
        return (0, 6, 5, 5, 7, 9)[n]
    return max(2*n + 1, 3*n - 18)


def compositions(m):
    if m == 0:
        yield ()
    for x in range(1, m + 1):
        for p in compositions(m - x):
            yield p + (x,)


def certificate(bound):
    checked = Counter()
    hits = set()

    def check(case, p, x, n, extra, d):
        checked[case] += 1
        moves = runs_after(d)
        score = extra + sum(moves) + 1
        if score > target(n):
            raise AssertionError((case, p, x, n, score, moves))
        if score == target(n):
            hits.add((n, case, p, x))

    # All three bounds in the note imply 3m <= bound + 18.
    for m in range((bound + 18)//3 + 1):
        for p in compositions(m):
            # A. The very next symbol differs from the last seed symbol.
            for j in range(1 if m else 2, bound + 20 - 3*m):
                check("A", p, j, m + j, 0, p + (j,))

            # B. Seed run of initial length 1 grows to h, then changes.
            if 3*m <= bound + 15:
                H = max(3, (p[-1] + 1) if p else 0, 19 - m)
                for h in range(2, H + 1):
                    d = p + (h, h)
                    if resistance(p + (h, 1)) != resistance(d):
                        check("B", p, h, m + h + 1, h - 1, d)

            # C. Seed run starts at h and grows just once.
            for h in range(1, (bound + 22 - 3*m)//4 + 1):
                d = p + (h, h + 1)
                if resistance(p + (h, h)) != resistance(d):
                    check("C", p, h, m + 2*h, 1, d)

    print("Boundary checks:", dict(sorted(checked.items())), "total", sum(checked.values()))
    print("Equalities (n, case, prefix, j or h):")
    for hit in sorted(hits):
        print(hit)

    expected = {(2, "A", (1,), 1), (3, "A", (1, 1), 1),
                (3, "B", (), 2), (4, "C", (2,), 1), (5, "B", (1, 1), 2)}
    expected.update((h+4, "B", (1, 1, 1), h) for h in range(2, 16))
    expected.update((h+6, "B", (2, 1, 1, 1), h) for h in (13, 14))
    if hits != expected:
        raise AssertionError(hits ^ expected)
    # At the only equality anchor for the unbounded B branches the slope is 3.
    if runs_after((2, 1, 1, 1, 14, 14)) != (14, 14):
        raise AssertionError("Wrong slope at the anchor")
    print("PASS: upper bound and equality representatives for n >= 2")


if __name__ == "__main__":
    certificate(binary_bound())
