"""Pyranim (OEIS A403522) Grundy values.

Position = order ideal X of intervals [i,j] (1<=i<=j<=n).  Equivalent encoding used
here (as in the OEIS Mathematica program): r[i] = largest j with [i,j] in X
(r[i] = i-1 if none), i = 1..n (0-based list).  A move picks [i,j] in X with
[i-1,j] or [i,j+1] not in X and sets r[u] = min(r[u], j-1) for all u <= i.

Usage: python grundy.py NMAX
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)


def mex(s):
    k = 0
    while k in s:
        k += 1
    return k


@lru_cache(maxsize=None)
def g(r):
    # r: tuple, r[i-1] = max right end for left end i (or i-1 if none)
    n = len(r)
    opts = set()
    for i in range(1, n + 1):
        ri = r[i - 1]
        for j in range(i, ri + 1):
            if i == 1 or j == ri or r[i - 2] < j:
                nr = tuple(min(x, j - 1) for x in r[:i]) + r[i:]
                opts.add(g(nr))
    return mex(opts)


def a(n):
    if n == 0:
        return 0
    return g(tuple([n] * n))


if __name__ == "__main__":
    import time
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    t = time.time()
    for n in range(nmax + 1):
        print(n, a(n), f"{time.time() - t:.1f}s", flush=True)
