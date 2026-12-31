"""mo-514705: hill-climb towards a union-closed family with NO universally abundant element
(claude, round 1).  See universal.py for the definition and why it matters (m = 1 case).

Objective (minimised, lexicographic): (number of universal elements j,
sum over universal j of min_i (2 N_ij - N_i) / N_i).  Moves: add / drop / flip a generator.
Annealing: a worse move is accepted with probability 0.05.
When 0 universal elements is reached, the exact m = 1 game is solved (lp_m1.game_value).

Usage: python climb_univ.py <seed> <n_min> <n_max> <restarts> <steps>
"""
import sys
import random
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from lp_m1 import closure, game_value  # noqa: E402


def objective(F, n):
    N = [0] * n
    NN = [[0] * n for _ in range(n)]
    for A in F:
        el = [i for i in range(n) if A >> i & 1]
        for i in el:
            N[i] += 1
            for k in el:
                NN[i][k] += 1
    cols = [i for i in range(n) if N[i] > 0]
    cnt = 0
    slack = 0.0
    for j in cols:
        w = min(((2 * NN[i][j] - N[i]) / N[i] for i in cols if i != j), default=1.0)
        if w >= 0:
            if ABUND:
                a = (2 * N[j] - (len(F) + 1)) / (len(F) + 1)  # abundance in F + {emptyset}
                if a < 0:
                    continue
                w = min(w, a)
            cnt += 1
            slack += w
    return (cnt, slack), N, NN, cols


ABUND = False


def objective_plain(F, n):
    global ABUND
    old, ABUND = ABUND, False
    try:
        return objective(F, n)
    finally:
        ABUND = old


def main():
    global ABUND
    seed, nmin, nmax, restarts, steps = map(int, sys.argv[1:6])
    ABUND = len(sys.argv) > 6 and sys.argv[6] == "abundant"
    rng = random.Random(seed)
    best = None
    for r in range(restarts):
        n = rng.randint(nmin, nmax)
        full = (1 << n) - 1
        gens = [rng.randint(1, full) for _ in range(rng.randint(2, n + 2))]
        F = closure(gens)
        F.discard(0)
        cur = objective(F, n)[0]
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
            ob, N, NN, cols = objective(F2, n)
            if ob <= cur or rng.random() < 0.05:
                gens, cur = g2, ob
            if ob[0] == 0 and ABUND:
                # F2 + {empty} has no element that is universal and abundant: the product
                # (F2+{empty}) x (F2+{empty}) on 2n points has no universal element.
                G = sorted(F2 | {0})
                P = {a | (b << n) for a in G for b in G}
                P.discard(0)
                n2 = 2 * n
                ob2, N, NN, cols = objective_plain(P, n2)
                M = [[(0 if i == k else Fraction(2 * NN[i][k] - N[i], N[i])) for i in cols]
                     for k in range(n2)]
                v, x = game_value(M)
                print("FACTOR without universal-abundant element: n=%d F2=%s; product has %d"
                      " universal elements; product game value=%s x'=%s"
                      % (n, sorted(F2), ob2[0], v, x), flush=True)
                if v < 0:
                    print("COUNTEREXAMPLE (m=1) on the product family")
                return
            if ob[0] == 0:
                M =[[(0 if i == k else Fraction(2 * NN[i][k] - N[i], N[i])) for i in cols]
                     for k in range(n)]
                v, x = game_value(M)
                print("NO UNIVERSAL ELEMENT n=%d F=%s game value=%s x'=%s cols=%s"
                      % (n, sorted(F2), v, x, cols), flush=True)
                if v < 0:
                    print("COUNTEREXAMPLE (m=1)")
                return
            if best is None or ob < best[0]:
                best = (ob, n, sorted(F2))
        if r % 10 == 0:
            print("restart", r, "n", n, "cur", cur, "best", best[0], best[1], flush=True)
    print("done; best", best)


if __name__ == "__main__":
    main()
