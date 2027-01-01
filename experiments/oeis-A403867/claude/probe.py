"""Probe for OEIS A403867 (Ali Sada): insertion sequence, conjectured permutation.

Start with [1]. In each iteration, go left to right: between each pair of adjacent
terms (a, b) insert the least unused positive integer v with gcd(v, a) = gcd(v, b) = 1
and |v - a| > 1, |v - b| > 1; after the last term append the least unused v coprime to
and differing by more than 1 from the last term. The sequence lists new terms in order
of introduction.

Checks: the first 74 terms against the OEIS data, then reports the smallest missing
positive integers after a number of iterations, and how late small numbers appear.
Standard library only; deterministic.
"""
from math import gcd
import sys
import time

OEIS = [1, 3, 5, 7, 8, 11, 10, 2, 13, 17, 9, 14, 19, 23, 15, 21, 4, 25, 27, 12, 16,
        20, 29, 31, 22, 33, 37, 18, 26, 41, 43, 32, 35, 45, 6, 39, 47, 38, 49, 53, 51,
        55, 59, 57, 24, 61, 65, 28, 67, 63, 40, 71, 69, 30, 73, 79, 75, 77, 34, 81, 83,
        46, 85, 87, 44, 89, 91, 56, 95, 97, 58, 101, 93, 50]


def run(iterations):
    L = [1]
    seq = [1]
    used = {1}
    low = 2  # smallest unused candidate

    def least(nbrs):
        nonlocal low
        while low in used:
            low += 1
        v = low
        while True:
            if v not in used and all(gcd(v, a) == 1 and abs(v - a) > 1 for a in nbrs):
                return v
            v += 1

    for _ in range(iterations):
        new = []
        for i in range(len(L)):
            new.append(L[i])
            nb = (L[i], L[i + 1]) if i + 1 < len(L) else (L[i],)
            v = least(nb)
            used.add(v)
            seq.append(v)
            new.append(v)
        L = new
    return seq, used


def main():
    iters = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    t0 = time.time()
    seq, used = run(iters)
    assert seq[:len(OEIS)] == OEIS, "mismatch with OEIS data"
    n = 1
    while n in used:
        n += 1
    pos = {v: i + 1 for i, v in enumerate(seq)}
    print(f"iterations={iters} terms={len(seq)} max={max(seq)} time={time.time()-t0:.1f}s")
    print("first 74 terms match OEIS data")
    print("all of 1..%d appear; smallest missing = %d" % (n - 1, n))
    miss = [k for k in range(1, 2 * n) if k not in used][:15]
    print("first missing values:", miss)
    # worst ratio index/value among values <= n-1
    worst = sorted(((pos[k] / k, k, pos[k]) for k in range(2, n)), reverse=True)[:8]
    print("latest appearances (index/value, value, index):", worst)
    # the left neighbour structure: 1 always stays first; its right neighbour each round
    # is a new term; report how small even numbers appear
    for k in (2, 4, 6, 10, 12, 30, 60, 210, 2310):
        if k in pos:
            print(f"a^-1({k}) = {pos[k]}")


if __name__ == "__main__":
    main()
