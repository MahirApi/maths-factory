"""OEIS A401850: number of sets {u, v, w} in Z^3 with u + v + w = 0, |u|^2 = |v|^2 = |w|^2 = 2n.
Empirical claim in the entry: all terms are divisible by 8.

The script enumerates the sets for n <= N, reproduces the OEIS data, and checks the reason
behind the claim: no nonidentity coordinate sign change diag(+-1, +-1, +-1) maps a set to
itself, so the group of 8 sign changes acts freely and every orbit has exactly 8 sets.

Run: python experiments/oeis-A401850/claude/probe.py [N]   (N = 1000 by default, about 20 s)
"""
import sys
from math import isqrt
from itertools import product


def sets(n):
    N, V = 2 * n, []
    r = isqrt(N)
    for x in range(-r, r + 1):
        for y in range(-r, r + 1):
            t = N - x * x - y * y
            if t < 0:
                continue
            z = isqrt(t)
            if z * z == t:
                V.append((x, y, z))
                if z:
                    V.append((x, y, -z))
    Vs = set(V)
    out = set()
    for u in V:
        for v in V:
            if u[0] * v[0] + u[1] * v[1] + u[2] * v[2] == -n:
                w = (-u[0] - v[0], -u[1] - v[1], -u[2] - v[2])
                assert w in Vs
                out.add(frozenset((u, v, w)))
    return out


SIGNS = [s for s in product((1, -1), repeat=3) if s != (1, 1, 1)]


def act(s, S):
    return frozenset(tuple(si * xi for si, xi in zip(s, x)) for x in S)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    data = [8, 0, 8, 8, 0, 0, 16, 0, 32, 0, 0, 8, 16, 0, 0, 8, 0, 0, 16, 0, 16, 0, 0, 0, 56, 0, 32,
            16, 0, 0, 16, 0, 0, 0, 0, 32, 16, 0, 16, 0, 0, 0, 16, 0, 0, 0, 0, 8, 72, 0, 0, 16, 0, 0,
            0, 0, 16, 0, 0, 0, 16, 0, 64, 8, 0, 0, 16, 0, 0, 0, 0, 0, 16, 0, 56, 16, 0, 0, 16]
    counts, fixed = [], 0
    for n in range(1, N + 1):
        S = sets(n)
        counts.append(len(S))
        fixed += sum(1 for T in S for s in SIGNS if act(s, T) == T)
    assert counts[:len(data)] == data[:N]
    print("data matches; n <=", N, "; sets fixed by a nonidentity sign change:", fixed,
          "; all counts divisible by 8:", all(c % 8 == 0 for c in counts))
