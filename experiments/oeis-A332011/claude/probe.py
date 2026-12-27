"""Probe for OEIS A332011 (scout, claude-opus-5-5, 2026-12-26).

Let k be the least positive number such that n AND floor(n/k) = 0; a(n) = floor(n/k).
Claim (Remy Sigrist, Feb 2020, "Apparently"): a(n) = 0 iff n = 0 or n is in A112714,
the numbers of the form c*2^m - 1 with c odd and c < 2^m.

Checks for n <= N (N = 10^5, about 10 s):
  1. the first terms match the OEIS data;
  2. the claimed equivalence;
  3. the witness of the proof: if n + 1 = c*2^m with c odd and c > 2^m, then
     floor(n/(c-1)) = 2^m and n AND 2^m = 0.
Standard library only.
"""
import time

DATA = [0, 0, 1, 0, 2, 2, 1, 0, 4, 4, 5, 0, 3, 2, 1, 0, 8, 8, 9, 4, 10, 10, 1, 0, 6, 6, 5, 4, 3, 2,
        1, 0, 16, 16, 17, 8, 18, 18, 9, 0, 20, 20, 21, 4, 3, 2, 1, 0, 12, 12, 12, 12, 10, 10, 9, 0,
        7, 6, 5, 4, 3, 2, 1, 0, 32, 32, 33, 16, 34, 34, 17, 8, 36, 36, 37, 4, 19, 2]


def a(n):
    k = 1
    while True:
        q = n // k
        if n & q == 0:
            return q
        k += 1


def split(n):
    """n + 1 = c * 2^m with c odd."""
    x, m = n + 1, 0
    while x % 2 == 0:
        x //= 2
        m += 1
    return x, m


def in_A112714(n):
    c, m = split(n)
    return m >= 1 and c < 2 ** m


def main(N=10**5):
    t0 = time.time()
    vals = [a(n) for n in range(N + 1)]
    assert vals[:len(DATA)] == DATA, "data mismatch"
    for n in range(1, N + 1):
        assert (vals[n] == 0) == in_A112714(n), n
        c, m = split(n)
        if c > 2 ** m:
            assert n // (c - 1) == 2 ** m and n & 2 ** m == 0, n
    print(f"A332011: a(n) = 0 iff n = 0 or n in A112714, checked for n <= {N} ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
