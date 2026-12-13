"""A392406. Independent finite proof that a binary continuation weighs at most
18 and has at most 11 terms. The same example attains both bounds."""
from itertools import groupby
from functools import lru_cache


@lru_cache(None)
def code(s):
    return tuple(len(list(g)) for _, g in groupby(s))


@lru_cache(None)
def R(s):
    return 0 if len(s) == 1 else 1 + R(code(s))


def feasible(w):
    # A basic suffix for each index, plus the skipped 1 when w[i] is 2.
    tags = list(range(len(w)+1))
    suffixes = [w[:i] for i in tags]
    for i, a in enumerate(w):
        if a == 2:
            tags.append(i)
            suffixes.append(w[:i] + (1,))

    def consistent(q):
        # Equal tags OR identical row data force equality. Close transitively.
        group = list(range(len(w)+1))
        first = {}
        for i, row in zip(tags, q):
            j = first.setdefault(row, i)
            if group[i] != group[j]:
                src, dst = group[i], group[j]
                group = [dst if x == src else x for x in group]
        return all(x != y for x, y in zip(group, group[1:]))

    def describe(ss):
        # Keep first-letter equality classes and the run-length encoding.
        classes = {}
        return tuple((classes.setdefault(s[0], len(classes)), code(s))
                     if s else (-1, ()) for s in ss)

    @lru_cache(None)
    def extend(rows, depth):
        if not consistent(rows):
            return False
        if depth == 0:
            return True  # Unknown cases are always retained.
        fresh = max(a for a, _ in rows) + 1
        for a in range(fresh + 1):
            # Hypothesize that the unknown prefix ends in a^t.
            parts = [(e[0], e[1:]) if b == a else (0, e) for b, e in rows]
            last_t = max([1] + [v[0] for _, v in parts if v]) + 1
            for t in range(1, last_t + 1):
                new = tuple((t+k,) + v for k, v in parts)
                # If the prefix consists of that one run, compute exactly.
                vals = [0 if t == 1 and b == -1 else 1 + R(s)
                        for (b, _), s in zip(rows, new)]
                if (all(vals[i] == value for i, value in zip(tags, vals))
                        and all(vals[i] != vals[i+1] for i in range(len(w)))):
                    return True
                # Otherwise encode the nonempty part before the final run.
                if extend(describe(new), depth-1):
                    return True
        return False

    return extend(describe(suffixes), 4)


def bound():
    layer = {()}
    longest = weight = 0
    for length in range(1, 13):
        layer = {u for w in layer for c in (1, 2) for u in (w + (c,),)
                 if u[1:] in layer and feasible(u)}
        if not layer:
            print(length, "words: 0")
            return longest, weight
        longest = length
        weight = max(weight, max(map(sum, layer)))
        print(length, "words:", len(layer), "maximum weight:", max(map(sum, layer)))
    raise AssertionError("Search did not close")


def witness():
    d = (1, 2, 1, 1, 2, 1, 1, 2, 2, 1, 2, 2, 1, 1, 2, 1, 2, 2, 1,
         2, 2, 1, 1, 2, 1, 1, 2, 1, 2, 2, 1, 1, 2, 1, 1, 1, 2, 2)
    initial = d
    w = ()
    while True:
        a = R(d + w)
        b = R(d + w + (1,))
        c = R(d + w + (2,))
        if a == b == c:
            break
        w += (1 if b != a else 2,)
    print("Attained by:", w)
    from raw_check import raw_score
    seed = tuple(-i for i, n in enumerate(initial, 1) for _ in range(n))
    if raw_score(seed) != 1 + sum(w):
        raise AssertionError("Raw score disagrees with witness")
    print("Raw witness seed length and score:", len(seed), 1 + sum(w))
    return len(w), sum(w)


if __name__ == "__main__":
    high = bound()
    low = witness()
    if high != low:
        raise AssertionError((high, low))
    print("Sharp bounds (length, weight):", high)
    from certificate import certificate
    certificate(high[1])
