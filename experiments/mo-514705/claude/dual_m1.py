"""mo-514705, m = 1: hunt in the region where the easy certificate fails (claude, round 1).

By LP duality the m = 1 claim holds for F (for every x >= 0) iff there is a probability
vector y on the elements with, for every element i of the union of F,
    E_{A in F, A contains i} y(A) >= (1 + y_i) / 2 .
A point mass y = e_j works iff P(j in A | i in A) >= 1/2 for all i ("j universally abundant").
This script hill-climbs over union-closed families to make
    s(F) = max_j min_{i != j} (2 P(j | i) - 1)
negative (no universally abundant element), and for every family reached with s < 0 it solves
the full game exactly (lp_m1.game_value). A negative game value is a counterexample.

Usage: python dual_m1.py <seed> <n_min> <n_max> <restarts> <steps>
"""
import sys
import random
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from lp_m1 import closure, game_value  # noqa: E402


def stats(F, n):
    N = [0] * n
    NN = [[0] * n for _ in range(n)]
    for A in F:
        el = [i for i in range(n) if A >> i & 1]
        for i in el:
            N[i] += 1
            for k in el:
                NN[i][k] += 1
    return N, NN


def s_value(F, n):
    N, NN = stats(F, n)
    cols = [i for i in range(n) if N[i] > 0]
    best = -2.0
    for j in cols:
        worst = min((2 * NN[i][j] - N[i]) / N[i] for i in cols if i != j) if len(cols) > 1 else 1
        best = max(best, worst)
    return best, N, NN, cols


def exact_game(N, NN, cols, n):
    M = [[(0 if i == k else Fraction(2 * NN[i][k] - N[i], N[i])) for i in cols]
         for k in range(n)]
    return game_value(M)


def main():
    seed, nmin, nmax, restarts, steps = map(int, sys.argv[1:6])
    rng = random.Random(seed)
    nneg = 0
    best_v = None
    for r in range(restarts):
        n = rng.randint(nmin, nmax)
        full = (1 << n) - 1
        gens = [rng.randint(1, full) for _ in range(rng.randint(2, n + 2))]
        F = closure(gens)
        F.discard(0)
        cur = s_value(F, n)[0]
        for _ in range(steps):
            g2 = list(gens)
            mv = rng.random()
            if mv < 0.35 and len(g2) > 2:
                g2.pop(rng.randrange(len(g2)))
            elif mv < 0.7:
                g2.append(rng.randint(1, full))
            else:
                j = rng.randrange(len(g2))
                g2[j] ^= 1 << rng.randrange(n)
                if g2[j] == 0:
                    continue
            F2 = closure(g2)
            F2.discard(0)
            sv, N, NN, cols = s_value(F2, n)
            if sv <= cur:
                gens, cur = g2, sv
            if sv < 0:
                nneg += 1
                v, x = exact_game(N, NN, cols, n)
                if best_v is None or v < best_v[0]:
                    best_v = (v, n, sorted(F2))
                if v < 0:
                    print("COUNTEREXAMPLE v=", v, "n=", n, "F=", sorted(F2), "x'=", x, "cols", cols)
                    return
        if r % 10 == 0:
            print("restart", r, "n", n, "s", round(cur, 4), "families with s<0:", nneg,
                  "min game value among them:", None if best_v is None else best_v[0], flush=True)
    print("done; families with s<0:", nneg, "best:", best_v)


if __name__ == "__main__":
    main()
