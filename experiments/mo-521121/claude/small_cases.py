"""Print the small data used by the `example` checks in MathsFactory/Mo521121/Statement.lean.
For a=b=2 and a=2,b=3: the antichains of R and T, rowmotion, and the distribution of S_k
for each k (as a dict value -> number of antichains), plus H_k.
Usage: python experiments/mo-521121/claude/small_cases.py
Standard library only, deterministic, runs in well under a second.
"""
from itertools import combinations


def leq(p, q):
    return p[0] <= q[0] and p[1] <= q[1]


def antichains(P):
    out = []
    for r in range(len(P) + 1):
        for A in combinations(P, r):
            if all(x == y or not leq(x, y) for x in A for y in A):
                out.append(frozenset(A))
    return out


def rho(P, A):
    C = [x for x in P if not any(leq(x, y) for y in A)]
    return frozenset(x for x in C if not any(y != x and leq(y, x) for y in C))


def S(P, k, A):
    s = 0
    for _ in range(k):
        s += len(A)
        A = rho(P, A)
    return s


def dist(P, k):
    d = {}
    for A in antichains(P):
        v = S(P, k, A)
        d[v] = d.get(v, 0) + 1
    return dict(sorted(d.items()))


def H(dR, dT):
    hi = max(list(dR) + list(dT))
    diff = [dR.get(e, 0) - dT.get(e, 0) for e in range(hi + 1)]
    for _ in range(2):
        acc, out = 0, []
        for c in diff:
            acc += c
            out.append(acc)
        assert out[-1] == 0
        diff = out[:-1]
    return diff


for a, b in [(2, 2), (2, 3)]:
    n = a + b
    R = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
    T = [(i, j) for i in range(1, a + 1) for j in range(1, n + 1) if i <= j <= n - i]
    print("a=%d b=%d |R|=%d |T|=%d #antichains R=%d T=%d" % (
        a, b, len(R), len(T), len(antichains(R)), len(antichains(T))))
    print("  T =", sorted(T))
    print("  rho_R(empty) =", sorted(rho(R, frozenset())), " rho_T(empty) =", sorted(rho(T, frozenset())))
    for k in range(1, n + 1):
        dR, dT = dist(R, k), dist(T, k)
        print("  k=%d  R:%s  T:%s  H=%s" % (k, dR, dT, H(dR, dT)))
