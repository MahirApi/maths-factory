"""mo-514705: hill-climb towards families whose LP certificate fails (claude, round 3).

For level m >= 1 (see cert_struct.py): c_k(B) = 2 N_{B+k} - N_B, gap_k(x) = sum_B c_k(B) x^B.
Score of a family (lower is "closer to a counterexample"):
  - if some k is m-universal (all c_k(B) >= 0): 1 + (#universal k)/n   (power sets score 2);
  - else: cert/|F|, where cert = max_y min_B sum_k y_k c_k(B) (exact LP, Fraction).
A score < 0 means the LP certificate fails; then a numeric search looks for x >= 0 with
max_k gap_k(x) < 0 (a genuine counterexample).

Moves: generators are either single sets (mode 0) or whole Z_n orbits (mode 1); a move
toggles one generator (add a random set/orbit, or delete one).

Usage: python climb_cert.py <seed> <n_min> <n_max> <m_min> <m_max> <restarts> <steps>
"""
import sys
import random
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from lp_m1 import closure  # noqa: E402
from cert_struct import coeffs, numeric, rot  # noqa: E402
from lp_m1 import game_value  # noqa: E402


def score(F, n, m):
    rows, msets = coeffs(F, n, m)
    nu = sum(1 for k in range(n) if all(c >= 0 for c in rows[k].values()))
    if nu:
        return Fraction(1) + Fraction(nu, n), rows
    cols = [B for B in msets if any(B in r for r in rows)]
    M = [[Fraction(-rows[k].get(B, 0)) for k in range(n)] for B in cols]
    v, _ = game_value(M)
    return Fraction(-v, len(F)), rows


def fam(gens, n, mode):
    sets = []
    for g in gens:
        if mode == 1:
            sets += [rot(g, n, r) for r in range(n)]
        else:
            sets.append(g)
    F = closure(sets)
    F.discard(0)
    return F


def rand_set(rng, n):
    while True:
        q = rng.uniform(0.15, 0.6)
        s = sum(1 << i for i in range(n) if rng.random() < q)
        if s:
            return s


def main():
    seed, nmin, nmax, mmin, mmax, restarts, steps = map(int, sys.argv[1:8])
    rng = random.Random(seed)
    best_all = {}
    for r in range(restarts):
        n = rng.randint(nmin, nmax)
        m = rng.randint(mmin, min(mmax, n - 2))
        mode = r % 2
        gens = [rand_set(rng, n) for _ in range(rng.randint(1, 3 if mode else 2 * n))]
        F = fam(gens, n, mode)
        if not F:
            continue
        cur, rows = score(F, n, m)
        for _ in range(steps):
            g2 = list(gens)
            if g2 and (rng.random() < 0.4 or len(g2) > (4 if mode else 3 * n)):
                g2.pop(rng.randrange(len(g2)))
            else:
                g2.append(rand_set(rng, n))
            if not g2:
                continue
            F2 = fam(g2, n, mode)
            if not F2:
                continue
            s2, rows2 = score(F2, n, m)
            if s2 <= cur:
                gens, F, cur, rows = g2, F2, s2, rows2
            if cur < 0:
                break
        key = (n, m, mode)
        if key not in best_all or cur < best_all[key][0]:
            best_all[key] = (cur, sorted(F), gens)
        if cur < 0:
            best = numeric(rows, n, rng, tries=80, steps=800)
            print("CERT FAILS n=%d m=%d mode=%d |F|=%d score=%s numeric=%.4g F=%s" % (
                n, m, mode, len(F), cur, best[0], sorted(F)), flush=True)
            if best[0] < -1e-9:
                print("CANDIDATE COUNTEREXAMPLE x=", best[1], flush=True)
                return
    for key in sorted(best_all):
        s, F, gens = best_all[key]
        print("n=%d m=%d mode=%d best score=%s (%.4f) |F|=%d gens=%s" % (
            key[0], key[1], key[2], s, float(s), len(F), gens))


if __name__ == "__main__":
    main()
