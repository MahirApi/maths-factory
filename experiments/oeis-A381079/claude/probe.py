"""Probe for OEIS A381079: partitions of n whose greatest multiplicity equals the
sum of their distinct parts.  Question on the entry: "Are there only 4 zeros?"

1. Brute force a(n) for n <= NMAX and compare with the OEIS data.
2. Check the explicit witnesses used in the claude notes for 1 <= n <= WMAX:
   n >= 16: parts k (once), 2 (k+3 times), 1 (j times), k = (n-7)//3, j = n-3k-6.
Runtime: about 15 s.
"""
from collections import Counter

NMAX = 40
WMAX = 20000
OEIS = [0, 1, 0, 0, 1, 1, 0, 3, 1, 3, 1, 2, 0, 7, 2, 6, 7, 11, 3, 19, 8, 22, 16, 32, 17, 48,
        21, 50, 39, 71, 35, 101, 58, 120, 89, 156, 97, 228, 133, 267, 203, 352, 228, 483,
        322, 571]


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield []
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield [p] + rest


def good(parts):
    c = Counter(parts)
    return bool(parts) and max(c.values()) == sum(c)


def witness(n):
    """An explicit partition of n with the property (None for n in {2, 3, 6, 12})."""
    small = {1: [1], 4: [2, 2], 5: [2, 1, 1, 1], 7: [3, 1, 1, 1, 1], 8: [2, 2, 2, 1, 1],
             9: [3, 3, 3], 10: [3, 3, 1, 1, 1, 1], 11: [5] + [1] * 6, 13: [6] + [1] * 7,
             14: [3, 3, 3, 3, 1, 1], 15: [7] + [1] * 8}
    if n in small:
        return small[n]
    if n >= 16:
        k = (n - 7) // 3
        j = n - 3 * k - 6
        return [k] + [2] * (k + 3) + [1] * j
    return None


a = [sum(1 for p in partitions(n) if good(p)) for n in range(NMAX + 1)]
assert a == OEIS[:NMAX + 1], (a, OEIS)
print("a(0..%d) matches OEIS; zeros at" % NMAX, [n for n in range(NMAX + 1) if a[n] == 0])
for n in range(1, WMAX + 1):
    w = witness(n)
    if n in (2, 3, 6, 12):
        assert w is None
        continue
    assert sum(w) == n and good(w), n
print("explicit witnesses checked for 1 <= n <= %d (n not in {2, 3, 6, 12})" % WMAX)
