"""OEIS A399793: largest size of a "bad" subset of {1..n}.

S is good if some f: S -> {-1,1} has |Sum x*f(x)| <= 1, bad otherwise.
a(n) = largest size of a bad subset of {1, ..., n}.

The entry's conjecture: a(n) = floor(n/2) for n == 2,3,4,5 (mod 8) and
a(n) = floor(n/2) - 1 for n == 0,1,6,7 (mod 8), for all n >= 13.

This script computes a(n) by brute force (largest k first, stopping at the first bad
k-subset), compares with the formula, and double-checks the n = 13 witness by
enumerating all sign vectors.  Run: python experiments/oeis-A399793/claude/probe.py [N]
"""
import sys
import time
from itertools import combinations, product


def bad(S):
    # S is good iff floor(T/2) is a subset sum (subset with sign +1 vs the rest).
    T = sum(S)
    reach = 1
    for x in S:
        reach |= reach << x
    return not (reach >> (T // 2)) & 1


def bad_by_signs(S):
    return all(abs(sum(s * x for s, x in zip(signs, S))) > 1
               for signs in product((1, -1), repeat=len(S)))


def formula(n):
    return n // 2 if n % 8 in (2, 3, 4, 5) else n // 2 - 1


def a(n):
    for k in range(n, 0, -1):
        for S in combinations(range(1, n + 1), k):
            if bad(S):
                return k, S
    return 0, ()


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    t = time.time()
    for n in range(2, N + 1):
        k, S = a(n)
        tag = "=" if k == formula(n) else ">"
        print(f"n={n:2d} a(n)={k:2d} formula={formula(n):2d} {tag} witness={S}  ({time.time() - t:.1f}s)",
              flush=True)
    W = (1, 2, 9, 10, 11, 12, 13)
    print("n=13 witness", W, "size", len(W), "bad by all 128 sign vectors:", bad_by_signs(W))
