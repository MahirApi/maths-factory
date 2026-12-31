"""mo-514705: exact certificate for Z_n-symmetric families (claude, round 3).

If F is invariant under the rotation i -> i+1 (mod n) and its union is [n], the certificate LP of
cert_struct.py can be symmetrised, so the uniform y_k = 1/n is optimal. Its value at an
m-set B is (1/n) * sum_{A in F, A ⊇ B} (2|A| - n - m)  (using sum_{k notin B} c_k(B)).
So the claim holds for F at level m (all x >= 0) whenever
    S(B) = sum_{A in F, A ⊇ B} (2|A| - n - m) >= 0   for every m-set B.
This script checks S(B) for closures of the Z_n-orbits of 1..3 generators, exhaustively
over one generator for small n and randomly otherwise, for all 1 <= m <= n - 2, and
reports the minimum S found (and any negative case, which would need the numeric search).

Usage: python cyclic_uniform.py <seed> <n_min> <n_max> <random_trials_per_n>
Runs (round 3): seed 1, n 4..9, 300 trials (about 1 min); seed 2, n 10..11, 40 trials (about 10
min). No negative S; minimum 0 (power-set tight case).
"""
import sys
import random
from itertools import combinations


def rot(s, n, r):
    full = (1 << n) - 1
    return ((s << r) | (s >> (n - r))) & full


def closure(sets):
    F = set()
    for g in sets:
        if g in F:
            continue
        new = {g | f for f in F}
        new.add(g)
        F |= new
    return F


def check(F, n):
    """min over m in 1..n-2 and m-sets B of S(B); B taken up to rotation (contains bit 0)."""
    sizes = {A: bin(A).count("1") for A in F}
    worst = None
    for m in range(1, n - 1):
        for c in combinations(range(1, n), m - 1):
            B = 1 | sum(1 << i for i in c)
            S = sum(2 * sizes[A] - n - m for A in F if A & B == B)
            if worst is None or S < worst[0]:
                worst = (S, m, B)
    return worst


def main():
    seed, nmin, nmax, trials = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    for n in range(nmin, nmax + 1):
        full = (1 << n) - 1
        cases = []
        if n <= 9:
            # every single generator (up to rotation: contains bit 0), excluding the full set
            cases += [[g] for g in range(1, full) if g & 1]
        for _ in range(trials):
            k = rng.randint(1, 3)
            cases.append([rng.randrange(1, full) for _ in range(k)])
        tot = 0
        best = None
        neg = 0
        for gens in cases:
            sets = [rot(g, n, r) for g in gens for r in range(n)]
            F = closure(sets)
            U = 0
            for A in F:
                U |= A
            if U != full:
                continue
            tot += 1
            w = check(F, n)
            if w is None:
                continue
            if best is None or w[0] < best[0]:
                best = (w[0], w[1], w[2], gens, len(F))
            if w[0] < 0:
                neg += 1
                if neg <= 5:
                    print("NEGATIVE n=%d m=%d B=%d S=%d gens=%s |F|=%d" % (
                        n, w[1], w[2], w[0], gens, len(F)), flush=True)
        print("n=%d families=%d negative=%d min S=%s (m=%s B=%s gens=%s |F|=%s)" % (
            n, tot, neg, best[0], best[1], best[2], best[3], best[4]), flush=True)


if __name__ == "__main__":
    main()
