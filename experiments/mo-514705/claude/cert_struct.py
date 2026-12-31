"""mo-514705: certificate test on structured families, all m (claude, round 2).

For a family F and level m >= 1, coefficient c_k(B) = 2 N_{B+k} - N_B for m-sets B not
containing k (see exhaust5.py), so gap_k(x) = sum_B c_k(B) x^B.
Test 1: an m-universal k (all c_k(B) >= 0).
Test 2 (exact LP): y in the simplex with sum_k y_k c_k(B) >= 0 for every B; then
        max_k gap_k(x) >= sum_k y_k gap_k(x) >= 0 for every x >= 0.  At m = 1 test 2 is
        equivalent to the claim (LP duality).
Families failing both get a numeric search for x with max_k gap_k(x) < 0.

Families: union closures of the edge sets of random graphs, random 3-uniform hypergraphs,
cyclic orbits (Z_n) of 1-3 random sets, and closures of random generators.  All m from 1 to
|U| - 1.

Usage: python cert_struct.py <seed> <n_min> <n_max> <trials>
"""
import sys
import random
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from lp_m1 import closure, game_value  # noqa: E402


def coeffs(F, n, m):
    Fl = list(F)

    def N(C):
        return sum(1 for A in Fl if A & C == C)
    msets = [sum(1 << i for i in c) for c in combinations(range(n), m)]
    Nc = {}
    rows = []
    for k in range(n):
        kb = 1 << k
        row = {}
        for B in msets:
            if B & kb:
                continue
            if B not in Nc:
                Nc[B] = N(B)
            if B | kb not in Nc:
                Nc[B | kb] = N(B | kb)
            c = 2 * Nc[B | kb] - Nc[B]
            if c:
                row[B] = c
        rows.append(row)
    return rows, msets


def certify(F, n, m):
    rows, msets = coeffs(F, n, m)
    for k in range(n):
        if all(c >= 0 for c in rows[k].values()):
            return "universal", None
    cols = [B for B in msets if any(B in r for r in rows)]
    M = [[Fraction(-rows[k].get(B, 0)) for k in range(n)] for B in cols]
    v, _ = game_value(M)
    cert = -v
    if cert >= 0:
        return "lp", cert
    return "fail", (rows, cert)


def numeric(rows, n, rng, tries=40, steps=400):
    terms = [[(c, [i for i in range(n) if B >> i & 1]) for B, c in r.items()] for r in rows]

    def val(x):
        best = -1e300
        for t in terms:
            g = 0.0
            for c, idx in t:
                p = c
                for i in idx:
                    p *= x[i]
                g += p
            best = max(best, g)
        return best
    best = None
    for _ in range(tries):
        x = [rng.random() ** 3 for _ in range(n)]
        s = sum(x)
        x = [t / s for t in x]
        cur = val(x)
        step = 0.3
        for _ in range(steps):
            y = [max(0.0, t + rng.gauss(0, step)) for t in x]
            s = sum(y)
            if s == 0:
                continue
            y = [t / s for t in y]
            vy = val(y)
            if vy < cur:
                x, cur = y, vy
            else:
                step *= 0.99
        if best is None or cur < best[0]:
            best = (cur, x)
    return best


def rot(s, n, r):
    full = (1 << n) - 1
    return ((s << r) | (s >> (n - r))) & full


def main():
    seed, nmin, nmax, trials = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    stats = {}
    for t in range(trials):
        n = rng.randint(nmin, nmax)
        kind = t % 4
        if kind == 0:  # graph
            p = rng.uniform(0.2, 0.7)
            gens = [(1 << a) | (1 << b) for a, b in combinations(range(n), 2) if rng.random() < p]
        elif kind == 1:  # 3-uniform
            p = rng.uniform(0.05, 0.4)
            gens = [sum(1 << i for i in c) for c in combinations(range(n), 3) if rng.random() < p]
        elif kind == 2:  # cyclic orbits
            gens = []
            for _ in range(rng.randint(1, 3)):
                s = sum(1 << i for i in range(n) if rng.random() < rng.uniform(0.15, 0.5))
                if s:
                    gens += [rot(s, n, r) for r in range(n)]
        else:
            q = rng.uniform(0.15, 0.6)
            gens = [sum(1 << i for i in range(n) if rng.random() < q) for _ in range(rng.randint(2, 2 * n))]
            gens = [g for g in gens if g]
        if not gens:
            continue
        F = closure(gens)
        F.discard(0)
        U = 0
        for A in F:
            U |= A
        u = bin(U).count("1")
        for m in range(1, u):
            res, info = certify(F, n, m)
            key = (kind, m)
            st = stats.setdefault(key, {"universal": 0, "lp": 0, "fail": 0})
            st[res] += 1
            if res == "fail":
                rows, cert = info
                best = numeric(rows, n, rng)
                print("NO CERT kind=%d n=%d m=%d |F|=%d cert=%s numeric min max-gap=%.3g gens=%s" % (
                    kind, n, m, len(F), cert, best[0], gens), flush=True)
                if best[0] < -1e-9:
                    print("CANDIDATE COUNTEREXAMPLE x=", best[1], "F=", sorted(F), flush=True)
                    return
    names = ["graph", "3-unif", "cyclic", "random"]
    for key in sorted(stats):
        print("%s m=%d %s" % (names[key[0]], key[1], stats[key]))


if __name__ == "__main__":
    main()
