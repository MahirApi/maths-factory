"""MO 507196 Statement 2: test the cubic-field construction.
Work in Z[t], t^3 = t - 1 (t the real root of x^3 - x + 1, about -1.3247).
Elements are integer triples (u, v, w) = u + v t + w t^2; since x^3 - x + 1 is
irreducible over Q, distinct triples are distinct reals, so all counts are exact.
A = {1, 1 - t^2, 1 - t - t^2, 1 + t - t^2},
B_N = {u + v t + w t^2 : |u|,|v|,|w| <= N, u = -1 mod 3}.
Prints |(A+B)A|, |BA| and the margin for N = 1..NMAX.
Usage: python experiments/mo-507196/claude/cubic.py [NMAX]"""
import sys


def mul(x, y):
    a0, a1, a2 = x
    b0, b1, b2 = y
    c0 = a0 * b0
    c1 = a0 * b1 + a1 * b0
    c2 = a0 * b2 + a1 * b1 + a2 * b0
    c3 = a1 * b2 + a2 * b1
    c4 = a2 * b2
    # t^3 = t - 1, t^4 = t^2 - t
    return (c0 - c3, c1 + c3 - c4, c2 + c4)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2])


def margin(A, B):
    S = {add(a, b) for a in A for b in B}
    big = {mul(a, s) for a in A for s in S}
    small = {mul(a, b) for a in A for b in B}
    return len(big), len(small)


A = [(1, 0, 0), (1, 0, -1), (1, -1, -1), (1, 1, -1)]
if __name__ == "__main__":
    # one argument NMAX: N = 1..NMAX; several arguments: exactly those N
    if len(sys.argv) > 2:
        Ns = [int(x) for x in sys.argv[1:]]
    else:
        Ns = range(1, (int(sys.argv[1]) if len(sys.argv) > 1 else 8) + 1)
    for N in Ns:
        r = range(-N, N + 1)
        B = [(u, v, w) for u in r for v in r for w in r if u % 3 == 2]
        big, small = margin(A, B)
        m = big - small
        print(N, "|B|", len(B), "|(A+B)A|", big, "|BA|", small, "margin", m,
              "m/N^3 %.3f" % (m / N ** 3), "m/N^2 %.2f" % (m / N ** 2))
