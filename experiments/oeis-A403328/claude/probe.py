"""Probe for OEIS A403328: maximum permanent of an n x n Hessenberg-Toeplitz matrix using the
integers 1..n+1. Conjecture (Fatih Sik): a(n) = A403267(n) for n >= 7, where A403267(n) is the
permanent with subdiagonal t_{-1} = n+1 and first row t_0, ..., t_{n-1} = n, n-1, ..., 1.

Uses the composition formula per = P_n, P_m = sum_j t_{j-1} s^{j-1} P_{m-j} (s = t_{-1}),
checked against the definition in experiments/oeis-A403329/claude/probe.py.

Checks, for n <= NMAX: brute-force maximum over all (n+1)! assignments, its maximizers, the
A403267 value; and, for each fixed s, whether the best t-order is "decreasing".
Usage: python experiments/oeis-A403328/claude/probe.py [NMAX]   (default 8, a few seconds)
"""
import itertools
import sys

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8


def P(s, t, n):
    out = [1]
    for m in range(1, n + 1):
        out.append(sum(t[j - 1] * s ** (j - 1) * out[m - j] for j in range(1, m + 1)))
    return out[n]


A403267 = [1, 1, 7, 91, 1726, 42665, 1293244, 46313751, 1911086344, 89231521149]
for n in range(1, NMAX + 1):
    best, arg = None, []
    per_s = {}
    for vals in itertools.permutations(range(1, n + 2)):
        s, t = vals[0], vals[1:]
        v = P(s, t, n)
        if best is None or v > best:
            best, arg = v, [vals]
        elif v == best:
            arg.append(vals)
        if s not in per_s or v > per_s[s][0]:
            per_s[s] = (v, t)
    conj = P(n + 1, tuple(range(n, 0, -1)), n)
    assert conj == A403267[n]
    dec = all(list(t) == sorted(t, reverse=True) for _, t in per_s.values())
    print(f"n={n}: max {best}, A403267 {conj}, equal {best == conj}, maximizers (s, t_0, ...) {arg[:3]}, "
          f"best order decreasing for every s: {dec}", flush=True)
