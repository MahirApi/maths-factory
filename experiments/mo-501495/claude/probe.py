"""Probe for MathOverflow 501495 (Jan Nienhaus).

Graph G_lambda: vertices = i-subsets of {0..n-1}; I ~ I' when they differ by one
element, edge exchanging a and b has weight lambda_a*lambda_b.  L = weighted
adjacency.  Conjecture: with sum lambda^2 = 1, lambda >= 0, the largest eigenvalue
of L is at most i(n-i)/n (attained at constant lambda).

Method: alternating maximisation of the bilinear-quadratic form
  F(lambda,u) = u^T L_lambda u  (|u| = |lambda| = 1, both >= 0),
since lambda_max(L) = max_u F.  For fixed lambda, the best u is the Perron vector
of L_lambda; for fixed u, F = lambda^T M(u) lambda and the best lambda is the
Perron vector of M(u).  Each step does not decrease F.  Many random restarts.
Standard library only, deterministic (fixed seed).
"""
import itertools
import math
import random
import sys


def build(n, i):
    subs = list(itertools.combinations(range(n), i))
    idx = {s: k for k, s in enumerate(subs)}
    edges = []  # (k, k2, a, b): from subset k remove a add b -> k2
    for k, s in enumerate(subs):
        ss = set(s)
        for a in s:
            for b in range(n):
                if b in ss:
                    continue
                t = tuple(sorted((ss - {a}) | {b}))
                edges.append((k, idx[t], a, b))
    return subs, edges


def perron(apply, dim, start, iters=400, shift=1.0):
    v = start[:]
    nv = math.sqrt(sum(x * x for x in v)) or 1.0
    v = [x / nv for x in v]
    for _ in range(iters):
        w = apply(v)
        w = [w[j] + shift * v[j] for j in range(dim)]
        nw = math.sqrt(sum(x * x for x in w))
        v = [x / nw for x in w]
    w = apply(v)
    return v, sum(v[j] * w[j] for j in range(dim))


def run(n, i, restarts, seed=1):
    rng = random.Random(seed * 1000 + n * 31 + i)
    subs, edges = build(n, i)
    N = len(subs)
    bound = i * (n - i) / n
    best = -1.0
    bestlam = None
    for r in range(restarts):
        lam = [rng.random() ** 3 for _ in range(n)]
        u = [1.0] * N
        val = 0.0
        for _ in range(60):
            def applyL(v, lam=lam):
                w = [0.0] * N
                for k, k2, a, b in edges:
                    w[k] += lam[a] * lam[b] * v[k2]
                return w
            u, val = perron(applyL, N, u, iters=60, shift=0.5)
            M = [[0.0] * n for _ in range(n)]
            for k, k2, a, b in edges:
                M[a][b] += u[k] * u[k2]
            def applyM(v, M=M):
                return [sum(M[a][b] * v[b] for b in range(n)) for a in range(n)]
            lam, val2 = perron(applyM, n, lam, iters=60, shift=0.5)
            lam = [max(x, 0.0) for x in lam]
        if val > best:
            best = val
            bestlam = lam[:]
    return best, bound, bestlam


if __name__ == "__main__":
    restarts = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    for n in range(3, 10):
        for i in range(1, n // 2 + 1):
            best, bound, lam = run(n, i, restarts)
            flag = "VIOLATION" if best > bound + 1e-9 else "ok"
            print(f"n={n} i={i} best={best:.9f} bound={bound:.9f} {flag} lam="
                  + ",".join(f"{x:.3f}" for x in sorted(lam, reverse=True)))
            sys.stdout.flush()
