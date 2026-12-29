"""Probe for the A393124 comment: with palindromes allowed, the smallest k > n whose
base-n and base-(n+1) digit reversals are equal appears to be A048268(n)
(= 10 for n = 3, 2n^2+3n+2 for n >= 4), except n = 2 (47 instead of 6643).

Usage: python experiments/oeis-A393124/claude/probe.py NMAX
Brute force over every k with n < k <= A048268(n), for 2 <= n <= NMAX.
"""
import sys


def rev(k, b):
    r = 0
    while k:
        r = r * b + k % b
        k //= b
    return r


def a048268(n):
    if n == 2:
        return 6643
    if n == 3:
        return 10
    return 2 * n * n + 3 * n + 2


def first(n, limit):
    for k in range(n + 1, limit + 1):
        if rev(k, n) == rev(k, n + 1):
            return k
    return None


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    bad = []
    for n in range(2, nmax + 1):
        f = first(n, a048268(n))
        if f != a048268(n):
            bad.append((n, f, a048268(n)))
    print("n range 2..%d, mismatches (n, smallest k, A048268(n)):" % nmax)
    for t in bad:
        print(t)


if __name__ == "__main__":
    main()
