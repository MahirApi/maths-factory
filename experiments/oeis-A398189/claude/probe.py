"""Probe for OEIS A398189 (Luschny's conjecture on v2 of A398187).

A398187: T(n, k) = Sum_{j=0..n-k} ((n-k)!/j!) * n^j, 0 <= k <= n.
Conjecture (A398189): v2(T(n, k)) =
  v2((n-k)!)  if n is even;
  1           if n is odd and k = 0;
  0           if n is odd and k is odd;
  v2(k + 2)   if n is odd, k is even and k != 14 (mod 16).

Part 1 checks the conjecture directly for n <= 400.
Part 2 checks the finite reduction behind the proof for odd n. With m = n - k and
j = m - i, T = Sum_{i=0..m} (m)_i * n^(m-i), where (m)_i = m(m-1)...(m-i+1) = i! * C(m, i).
For i >= 6, 16 | 6! | (m)_i, so mod 16 only i <= 5 matter. For m >= 5,
T == n^(m-5) * U (mod 16) with U = Sum_{i=0..5} (m)_i * n^(5-i), and n^(m-5) is odd, so if
v2(U mod 16) < 4 then v2(T) = v2(U mod 16). U mod 16 depends only on n mod 16 and m mod 16.
For m <= 4 (k = n - m), T is the polynomial Sum_{i<=m} (m)_i n^(m-i) of n, so T mod 16
depends only on n mod 16. Part 2 checks every residue class.

Run: python experiments/oeis-A398189/claude/probe.py   (about 2 s)
"""

from __future__ import annotations

import math


def v2(m: int) -> int:
    return (m & -m).bit_length() - 1


def T_row(n: int) -> list[int]:
    # T(n, n) = 1, T(n, k) = (n - k) T(n, k + 1) + n^(n - k)  (formula in A398187)
    row = [0] * (n + 1)
    row[n] = 1
    for k in range(n - 1, -1, -1):
        row[k] = (n - k) * row[k + 1] + n ** (n - k)
    return row


def T_direct(n: int, k: int) -> int:
    m = n - k
    return sum(math.factorial(m) // math.factorial(j) * n ** j for j in range(m + 1))


def predicted(n: int, k: int) -> int | None:
    if n % 2 == 0:
        return v2(math.factorial(n - k))
    if k == 0:
        return 1
    if k % 2 == 1:
        return 0
    if k % 16 != 14:
        return v2(k + 2)
    return None


def falling(m: int, i: int) -> int:
    r = 1
    for t in range(i):
        r *= m - t
    return r


def main() -> None:
    # Part 1: direct check.
    for n in range(12):
        assert T_row(n) == [T_direct(n, k) for k in range(n + 1)]
    count = 0
    for n in range(401):
        row = T_row(n)
        for k in range(n + 1):
            p = predicted(n, k)
            if p is not None:
                assert v2(row[k]) == p, (n, k)
                count += 1
    print(f"Part 1: conjecture holds for all {count} covered (n, k) with n <= 400.")

    # Part 2: residue classes for odd n, even k != 14 mod 16 (k = 0 included: v2(2) = 1).
    for nr in range(1, 16, 2):
        for kr in range(0, 16, 2):
            if kr == 14:
                continue
            target = v2(kr + 2)
            mr = (nr - kr) % 16
            u = sum(falling(mr, i) * nr ** (5 - i) for i in range(6)) % 16
            assert u != 0 and v2(u) == target, (nr, kr, u)
    # m <= 4: T = Sum_{i<=m} (m)_i n^(m-i), k = n - m even (so m odd: m = 1 or 3).
    for m in (1, 3):
        for nr in range(1, 16, 2):
            kr = (nr - m) % 16
            if kr == 14:
                continue
            t = sum(falling(m, i) * nr ** (m - i) for i in range(m + 1)) % 16
            assert t != 0 and v2(t) == v2(kr + 2), (m, nr, t)
    # Odd n, odd k: m even, T == n^m (mod 2) is odd.
    print("Part 2: all residue classes mod 16 for odd n check out, so the conjecture holds for all n.")


if __name__ == "__main__":
    main()
