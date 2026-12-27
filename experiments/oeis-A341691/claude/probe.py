"""Probe for OEIS A341691 (scout, claude-opus-5-5, 2026-12-26).

a(0) = 0, and for n > 0, a(n) = n - a(k) where k is the greatest number < n such that
n AND a(k) = a(k).
Claim (Remy Sigrist, Feb 2021, "Apparently"): a(n) = n - a(n - A006519(n)), where A006519(n)
is the lowest set bit of n.

Computes a(n) from the definition for n < N (N = 2^20, about 2 s) and checks:
  1. the first terms match the OEIS data;
  2. the claim;
  3. the facts used in the proof: a(n) is a binary submask of n, a(n) is odd for odd n,
     a(2n) = 2a(n), and for odd n the chosen k is n - 1.
Standard library only.
"""
import time

DATA = [0, 1, 2, 1, 4, 1, 2, 5, 8, 1, 2, 9, 4, 9, 10, 5, 16, 1, 2, 17, 4, 17, 18, 5, 8, 17, 18, 9,
        20, 9, 10, 21, 32, 1, 2, 33, 4, 33, 34, 5, 8, 33, 34, 9, 36, 9, 10, 37, 16, 33, 34, 17, 36,
        17, 18, 37, 40, 17, 18, 41, 20, 41, 42, 21, 64, 1, 2, 65, 4, 65, 66, 5, 8, 65]


def main(N=2**20):
    t0 = time.time()
    a = [0]
    chosen = [None]
    for n in range(1, N):
        k = n - 1
        while a[k] & n != a[k]:
            k -= 1  # terminates: a[0] = 0
        a.append(n - a[k])
        chosen.append(k)
    assert a[:len(DATA)] == DATA, "data mismatch"
    for n in range(1, N):
        low = n & -n
        assert a[n] == n - a[n - low], n
        assert a[n] & n == a[n], n
        if n % 2:
            assert a[n] % 2 == 1 and chosen[n] == n - 1, n
        if 2 * n < N:
            assert a[2 * n] == 2 * a[n], n
    print(f"A341691: a(n) = n - a(n - lowbit(n)) for all 0 < n < {N} ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
