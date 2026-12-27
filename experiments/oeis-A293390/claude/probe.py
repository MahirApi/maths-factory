"""Probe for OEIS A293390 (claude scout, 2026-12-26).

A293390(n): least m such that the exponents in the binary expansion of n are pairwise distinct
mod m; a(0) = 0. Comment (Remy Sigrist, Oct 2017): "Apparently, a(n) = A000120(n) iff n = 0 or
n belongs to A100290." A100290: numbers k >= 1 divisible by A038573(k) = 2^A000120(k) - 1.

Checks, for 0 <= n < 2^LOGN:
  1. a(n) against the OEIS data (first 87 terms);
  2. a(n) = popcount(n)  <=>  n = 0 or (2^popcount(n) - 1) | n;
  3. the lemma behind the proof: for w >= 1, a multiset of w residues in [0, w) with
     sum of 2^r == 0 (mod 2^w - 1) has distinct elements (exhaustive for w <= 8).
Runtime: about 10 s. Standard library only.
"""
from itertools import combinations_with_replacement

LOGN = 18

DATA = [0, 1, 1, 2, 1, 3, 2, 3, 1, 2, 3, 4, 2, 4, 3, 4, 1, 3, 2, 5, 3, 3, 4, 5, 2, 5, 4, 5, 3, 5,
        4, 5, 1, 2, 3, 3, 2, 4, 5, 6, 3, 4, 3, 6, 4, 4, 5, 6, 2, 3, 5, 6, 4, 6, 5, 6, 3, 6, 5, 6,
        4, 6, 5, 6, 1, 4, 2, 4, 3, 5, 3, 7, 2, 4, 4, 4, 5, 5, 6, 7, 3, 5, 4, 7, 3, 5, 6]


def a(n):
    if n == 0:
        return 0
    x = [i for i in range(n.bit_length()) if n >> i & 1]
    m = 1
    while len({e % m for e in x}) != len(x):
        m += 1
    return m


if __name__ == "__main__":
    print("data match:", [a(n) for n in range(len(DATA))] == DATA)
    bad = []
    for n in range(1 << LOGN):
        w = bin(n).count("1")
        lhs = a(n) == w
        rhs = n == 0 or n % ((1 << w) - 1) == 0
        if lhs != rhs:
            bad.append(n)
    print(f"equivalence checked for n < 2^{LOGN}: mismatches = {bad[:10]}")
    ok = True
    for w in range(1, 9):
        for ms in combinations_with_replacement(range(w), w):
            if sum(1 << r for r in ms) % ((1 << w) - 1) == 0 and len(set(ms)) != w:
                ok = False
                print("lemma fails:", w, ms)
    print("lemma (w <= 8) holds:", ok)
