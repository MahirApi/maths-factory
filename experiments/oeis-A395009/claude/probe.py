"""Probe for OEIS A395009 and A393813 (scout, claude).

phi = (1+sqrt 5)/2, {x} = fractional part.
A395009(n) = greatest k < n with {phi k} < {phi n}  (k = 0 always qualifies).
A393813(n) = the k in [0, n) with {phi k} < {phi n} maximizing {phi k}.
Empirical claims (OEIS):
  A395009: a(n) = 0 iff n in A001519 = {1, 2, 5, 13, 34, ...} (= F(2m-1)).
  A393813: a(n) = 0 iff n in A001519, and a(n) = 1 + a(n-1) otherwise.

Exact arithmetic: {phi k} is compared through integers only.
floor(phi k) = (k + isqrt(5 k^2)) // 2 since k sqrt5 is irrational for k > 0.
{phi a} < {phi b}  <=>  (a - b) phi < fa - fb  with fa = floor(phi a), etc.
Write d = a - b, e = fa - fb: d (1 + sqrt5)/2 < e  <=>  d sqrt5 < 2e - d.
Standard library only, deterministic.  Usage: probe.py [N]
"""
import sys
from math import isqrt
from bisect import bisect_left, insort


def fl(k):
    return (k + isqrt(5 * k * k)) // 2


def lt_sqrt5(d, r):
    """Return d*sqrt5 < r exactly (d, r integers; d*sqrt5 irrational unless d = 0)."""
    if d == 0:
        return 0 < r
    if d > 0:
        return r > 0 and 5 * d * d < r * r
    # d < 0: d sqrt5 is negative
    if r >= 0:
        return True
    return 5 * d * d > r * r


def frac_lt(a, b):
    d = a - b
    e = fl(a) - fl(b)
    return lt_sqrt5(d, 2 * e - d)


class Key:
    __slots__ = ("k",)

    def __init__(self, k):
        self.k = k

    def __lt__(self, other):
        return frac_lt(self.k, other.k)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    fibset = set()
    a, b = 1, 1  # F(1), F(2)
    # A001519: 1, 1, 2, 5, 13, ...: F(2m-1)
    f = [0, 1]
    while f[-1] <= 4 * N:
        f.append(f[-1] + f[-2])
    for m in range(1, len(f)):
        if (m % 2 == 1) and f[m] <= N:
            fibset.add(f[m])
    fibset.add(1)

    # A395009 via record minima, O(N)
    rec = None
    bad1 = 0
    for n in range(1, N + 1):
        is_rec = rec is None or frac_lt(n, rec)
        if is_rec:
            rec = n
        if is_rec != (n in fibset):
            bad1 += 1
            if bad1 < 10:
                print("A395009 zero-claim failure at n =", n)
    print(f"A395009: a(n)=0 iff n in A001519 checked for 1 <= n <= {N}: failures {bad1}")

    # A393813 via sorted list of keys (predecessor), plus first data check
    data_3813 = [0, 0, 1, 2, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 0, 1, 2, 3, 4, 5]
    data_5009 = [0, 0, 2, 2, 0, 5, 5, 7, 7, 5, 10, 10, 0, 13, 13, 15, 15, 13, 18, 18,
                 20, 20, 18, 23, 23, 13, 26]
    keys = [Key(0)]  # sorted by fractional part
    prev = None
    bad2 = 0
    m3813 = 0
    for n in range(1, N + 1):
        kn = Key(n)
        i = bisect_left(keys, kn)
        pred = keys[i - 1].k  # keys[0] is k = 0 with frac 0, always smaller
        if n <= len(data_3813) and pred != data_3813[n - 1]:
            print("A393813 data mismatch at", n, pred)
        expect_zero = n in fibset
        ok = (pred == 0) if expect_zero else (prev is not None and pred == prev + 1)
        if not ok:
            bad2 += 1
            if bad2 < 10:
                print("A393813 claim failure at n =", n, "pred", pred, "prev", prev)
        insort(keys, kn)
        prev = pred
    print(f"A393813: claims checked for 1 <= n <= {N}: failures {bad2}")

    # A395009 data check (brute force greatest k)
    for n in range(1, len(data_5009) + 1):
        g = max(k for k in range(0, n) if k == 0 or frac_lt(k, n))
        if g != data_5009[n - 1]:
            print("A395009 data mismatch at", n, g)
    print("data checks done")


if __name__ == "__main__":
    main()
