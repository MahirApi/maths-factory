"""Grundy values of mirror-symmetric Pyranim positions.

A position is encoded by the partition lam (removed cells): lam[i-1] = n - r[i] =
number of removed intervals with left end i.  Mirror symmetry [i,j] <-> [n+1-j,n+1-i]
is conjugation of lam.  Usage: python symmetric.py n
"""
import sys
from grundy import g


def conj(lam):
    n = len(lam)
    return tuple(sum(1 for x in lam if x > c) for c in range(n))


def partitions_in_staircase(n):
    # lam_1 >= lam_2 >= ... >= lam_n >= 0, lam_i <= n+1-i
    def rec(i, prev):
        if i > n:
            yield ()
            return
        for v in range(min(prev, n + 1 - i), -1, -1):
            for rest in rec(i + 1, v):
                yield (v,) + rest
    yield from rec(1, n)


def r_of(lam):
    n = len(lam)
    return tuple(n - x for x in lam)


if __name__ == "__main__":
    n = int(sys.argv[1])
    res = []
    for lam in partitions_in_staircase(n):
        if conj(lam) == lam:
            res.append((lam, g(r_of(lam))))
    for lam, v in res:
        d = sum(1 for i, x in enumerate(lam) if x >= i + 1)
        print(v, "durfee", d, [x for x in lam if x])
