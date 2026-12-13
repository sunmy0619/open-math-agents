"""Independent small-size and witness check. Does not import certificate.py."""
from itertools import product


def lengths(s):
    out = [1]
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            out[-1] += 1
        else:
            out.append(1)
    return tuple(out)


def raw_r(s):
    count = 0
    while len(s) != 1:
        s = lengths(s)
        count += 1
    return count


def raw_score(seed):
    s = seed
    for _ in range(10 * len(seed) + 100):
        y = raw_r(s)
        if len(s) >= 2 and s[-1] == y:
            d = lengths(s)
            if len(d) == 1 or d[-1] > d[-2]:
                # The full current run, including any part in the seed, is final.
                return max(0, len(s) - d[-1] + 1 - len(seed))
        s += (y,)
    raise AssertionError(("guard reached", seed))


def all_types(n):
    # Each bit specifies a cut. Negative labels ensure an initial mismatch.
    for mask in product((0, 1), repeat=n-1):
        s = (-1,)
        for bit in mask:
            s += (s[-1] - bit,)
        yield s
        t = raw_r(s)
        yield tuple(t if x == s[-1] else x for x in s)


def witnesses(n):
    if n == 1:
        yield (1,)
    elif n <= 3:
        yield tuple(range(10, 10+n))
        if n == 3:
            yield (10, 10, 3)
    elif n == 4:
        yield (10, 10, 11, 4)
    elif n == 5:
        yield (10, 11, 12, 12, 5)
    if 6 <= n <= 19:
        yield (10, 11, 12) + (13,) * (n - 4) + (5,)
    if n >= 19:
        yield (10, 10, 11, 12, 13) + (14,) * (n - 6) + (6,)


def kind(s):
    return lengths(s), s[-1] == raw_r(s)


def verify():
    initial = [0, 6, 5, 5, 7, 9, 13, 15, 17, 19, 21, 23, 25, 27, 29]
    total = 0
    for n in range(1, len(initial)):
        scores = {kind(s): raw_score(s) for s in all_types(n)}
        top = max(scores.values())
        winners = {k for k, a in scores.items() if a == top}
        if (top != initial[n] or len(scores) != 2**n
                or winners != {kind(s) for s in witnesses(n)}):
            raise AssertionError((n, top, winners))
        total += len(scores)
        print("n =", n, "maximum =", top, "winning types =", len(winners))
    print("Raw seed types checked:", total)
    for n in [*range(15, 73), 73, 100, 257, 512]:
        for s in witnesses(n):
            if len(s) != n or raw_score(s) != max(2*n+1, 3*n-18):
                raise AssertionError(("witness", n))
    print("PASS: witness checks for 15..73, 100, 257 and 512")


if __name__ == "__main__":
    verify()
