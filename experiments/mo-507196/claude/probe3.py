"""Probe MO 507196 Statement 2 with structured sets: A = {1, t} or {1, t, t^2}
(t rational), B an arithmetic progression x0 + k*d (k < n), or a geometric
progression x0 * t^k, with x0, d drawn from a small rational grid.
Prints the smallest margin |(A+B)A| - |BA| seen and any failure.
Usage: python experiments/mo-507196/claude/probe3.py"""
from fractions import Fraction as F


def sumset(X, Y):
    return {x + y for x in X for y in Y}


def prodset(X, Y):
    return {x * y for x in X for y in Y}


ts = sorted({F(p, q) for p in range(-6, 7) for q in range(1, 5) if F(p, q) not in (0, 1)})
grid = sorted({F(p, q) for p in range(-6, 7) for q in range(1, 5)})
best = None
fails = 0
for t in ts:
    for A in ([F(1), t], [F(1), t, t * t]):
        for x0 in grid:
            for d in [t - 1, 1, t, 1 / t, t * t - 1] + [g for g in grid if g > 0][:6]:
                if d == 0:
                    continue
                for n in range(1, 8):
                    for B in ([x0 + k * d for k in range(n)], [x0 * t ** k for k in range(n)]):
                        if len(set(B)) < n:
                            continue
                        m = len(prodset(sumset(A, B), A)) - len(prodset(B, A))
                        if best is None or m < best[0]:
                            best = (m, A, B)
                        if m < 0:
                            fails += 1
                            if fails <= 10:
                                print("fail", A, B, m)
print("failures", fails)
print("smallest margin", best)
