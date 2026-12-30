"""Probe for OEIS A371787 (Bala's conjecture, Jun 04 2024).

a(n) = Sum_{k=0..floor(n/2)} (-1)^k * C(5n-k, n-2k)   (definition)
Conjecture: a(n) = Sum_{k=0..n} C(3n+2k-1, k).

Also tests a two-parameter generalisation
  L(m, n) = Sum_{j} (-1)^j C(m+2n-j, n-2j)
  R(m, n) = Sum_{k=0..n} C(m+2k-1, k)
to see whether the identity holds for independent m (then m = 3n is a special case).
Standard library only; runs in well under a minute.
"""
from math import comb


def C(a, b):
    if b < 0 or a < 0 or b > a:
        return 0
    return comb(a, b)


def lhs(m, n):
    return sum((-1) ** j * C(m + 2 * n - j, n - 2 * j) for j in range(n // 2 + 1))


def rhs(m, n):
    # C(-1, 0) = 1 convention for m = 0, k = 0
    total = 0
    for k in range(n + 1):
        top = m + 2 * k - 1
        if top == -1 and k == 0:
            total += 1
        else:
            total += C(top, k)
    return total


def main():
    bad = [n for n in range(0, 401) if lhs(3 * n, n) != rhs(3 * n, n)]
    print("A371787 conjecture fails for n in 0..400 at:", bad[:20])
    print("first terms:", [lhs(3 * n, n) for n in range(8)])
    gen_bad = [(m, n) for m in range(1, 61) for n in range(0, 61) if lhs(m, n) != rhs(m, n)]
    print("general identity L(m,n)=R(m,n), 1<=m<=60, 0<=n<=60: failures", len(gen_bad), gen_bad[:10])


if __name__ == "__main__":
    main()
