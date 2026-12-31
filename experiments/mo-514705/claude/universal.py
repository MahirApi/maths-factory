"""mo-514705: test the sufficient condition for m = 1 (claude, round 1).

"Universally abundant element": j with |{A in F: i, j in A}| >= |{A in F: i in A}| / 2 for every
element i of the union of F.  If it exists, y = e_j is a dual certificate and the m = 1 claim
holds for F and every x >= 0 (see dual_m1.py).  Here we look for families WITHOUT such j.

Families: closures of random generators, and closures of cyclic orbits of random sets
(Z_n-symmetric families, where one bad pair (i, j) already kills every j).
Exact integer arithmetic.

Usage: python universal.py <seed> <n_min> <n_max> <trials>
"""
import sys
import random

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from lp_m1 import closure  # noqa: E402


def has_universal(F, n):
    N = [0] * n
    NN = [[0] * n for _ in range(n)]
    for A in F:
        el = [i for i in range(n) if A >> i & 1]
        for i in el:
            N[i] += 1
            for k in el:
                NN[i][k] += 1
    cols = [i for i in range(n) if N[i] > 0]
    for j in cols:
        if all(2 * NN[i][j] >= N[i] for i in cols):
            if ABUNDANT_TOO and 2 * N[j] < len(F) + 1:  # F given without the empty set
                continue
            return True, j
    return False, None


# second mode: ask for j universal AND abundant in F + {emptyset}.  A family failing this,
# placed on two disjoint ground sets and multiplied (F1 x F2 = {A u B}), has no universal
# element at all, hence is a candidate m = 1 counterexample.
ABUNDANT_TOO = len(sys.argv) > 5 and sys.argv[5] == "abundant"


def rot(s, n, r):
    full = (1 << n) - 1
    return ((s << r) | (s >> (n - r))) & full


def main():
    seed, nmin, nmax, trials = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    counts = {}
    for t in range(trials):
        n = rng.randint(nmin, nmax)
        full = (1 << n) - 1
        cyclic = t % 2 == 1
        p = rng.uniform(0.15, 0.6)
        gens = []
        for _ in range(rng.randint(1, n if cyclic else 2 * n)):
            s = sum(1 << i for i in range(n) if rng.random() < p)
            if s:
                gens.append(s)
        if not gens:
            continue
        if cyclic:
            gens = [rot(g, n, r) for g in gens for r in range(n)]
        F = closure(gens)
        F.discard(0)
        ok, j = has_universal(F, n)
        key = (n, cyclic)
        c = counts.setdefault(key, [0, 0])
        c[0] += 1
        if not ok:
            c[1] += 1
            if c[1] <= 3:
                print("NO universal element: n=%d cyclic=%s |F|=%d gens=%s" % (n, cyclic, len(F), gens[:n]))
    for key in sorted(counts):
        print("n=%d cyclic=%s families=%d without_universal=%d" % (key[0], key[1], *counts[key]))


if __name__ == "__main__":
    main()
