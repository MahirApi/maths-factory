"""Mirror of the finite checks decided in MathsFactory/OeisA398189/Proof.lean.

Q(a, X, Y) is six steps of S(m+1) = (m+1) S(m) + X^(m+1) modulo 16 starting at m = a, with the
old value dropped (its coefficient (a+1)...(a+6) is 0 mod 16) and Y = X^a.
check_big: for all a, X mod 16 with X odd, k = X - (a+6) even and k != 14:
  Q(a, X, X^(a mod 4)) != 0 and w(Q) = w(k + 2).
check_small: for odd m < 6 and odd X with X - m != 14: F(X, m) != 0 and w(F) = w(X - m + 2).
Also cross-checks S(m+6) mod 16 == Q(m mod 16, n mod 16, n^m mod 16) on actual values.

Run: python experiments/oeis-A398189/claude/lean_checks.py   (well under 1 s)
"""

import math


def w(s: int) -> int:
    if s % 2 == 1:
        return 0
    if s % 4 == 2:
        return 1
    if s % 8 == 4:
        return 2
    return 3


def Q(a: int, X: int, Y: int) -> int:
    return ((a + 6) * (a + 5) * (a + 4) * (a + 3) * (a + 2) * Y * X
            + (a + 6) * (a + 5) * (a + 4) * (a + 3) * Y * X ** 2
            + (a + 6) * (a + 5) * (a + 4) * Y * X ** 3
            + (a + 6) * (a + 5) * Y * X ** 4 + (a + 6) * Y * X ** 5 + Y * X ** 6) % 16


def F(X: int, m: int) -> int:
    v = 1
    for t in range(m):
        v = ((t + 1) * v + X ** (t + 1)) % 16
    return v


def S(m: int, x: int) -> int:
    return sum(math.factorial(m) // math.factorial(j) * x ** j for j in range(m + 1))


def main() -> None:
    assert all((a + 1) * (a + 2) * (a + 3) * (a + 4) * (a + 5) * (a + 6) % 16 == 0 for a in range(16))
    assert all(pow(X, 4, 16) == 1 for X in range(1, 16, 2))
    cases = 0
    for a in range(16):
        for X in range(1, 16, 2):
            k = (X - (a + 6)) % 16
            if k % 2 == 0 and k != 14:
                q = Q(a, X, pow(X, a % 4, 16))
                assert q != 0 and w(q) == w((k + 2) % 16), (a, X, q, k)
                cases += 1
    print("check_big cases:", cases)
    small = 0
    for X in range(1, 16, 2):
        for m in (1, 3, 5):
            k = (X - m) % 16
            if k != 14:
                f = F(X, m)
                assert f != 0 and w(f) == w((k + 2) % 16), (X, m, f)
                small += 1
    print("check_small cases:", small)
    for m in range(0, 60):
        for x in range(0, 40):
            assert S(m + 6, x) % 16 == Q(m % 16, x % 16, pow(x, m, 16)), (m, x)
            assert S(m, x) % 16 == F(x % 16, m), (m, x)
    print("S(m+6) mod 16 == Q and S(m) mod 16 == F for m < 60, x < 40: ok")


if __name__ == "__main__":
    main()
