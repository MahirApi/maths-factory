"""mo-514705, case m = 1, solved exactly as a matrix game (claude, screen round 1).

For m = 1 the gap of element k is linear in x:
    gap_k(x) = sum_{i != k} x_i * (2 N_{ik} - N_i),
N_i = #{A in F : i in A}, N_{ik} = #{A in F : i, k in A}.  (The term i = k vanishes.)
A counterexample at m = 1 exists for F iff the game value
    v(F) = min_{x in simplex} max_k gap_k(x)
is negative. We compute v exactly with a Fraction simplex (Bland's rule), then run a local
search over generator sets of F that minimises v / |F|.

Usage: python lp_m1.py <seed> <n_min> <n_max> <restarts> <steps>
Deterministic for a given seed.
"""
import sys
import random
from fractions import Fraction


def closure(gens):
    F = set()
    for g in gens:
        new = {g}
        for f in F:
            new.add(f | g)
        F |= new
        # unions with the new sets as well
        changed = True
        while changed:
            changed = False
            add = set()
            for a in new:
                for b in F:
                    u = a | b
                    if u not in F:
                        add.add(u)
            if add:
                F |= add
                new = add
                changed = True
    return F


DIAG = Fraction(0)  # diagonal bonus c*N_k; v_c >= v, so v_c < 0 is still a counterexample


def game_matrix(F, n):
    N = [0] * n
    NN = [[0] * n for _ in range(n)]
    for A in F:
        el = [i for i in range(n) if A >> i & 1]
        for i in el:
            N[i] += 1
            for k in el:
                NN[i][k] += 1
    cols = [i for i in range(n) if N[i] > 0]
    # column i rescaled by 1/N_i (x'_i = N_i x_i): entry 2 P(k | i) - 1, diagonal DIAG
    M = [[(DIAG if i == k else Fraction(2 * NN[i][k] - N[i], N[i])) for i in cols]
         for k in range(n)]
    return M, cols


def simplex_max(A, b, c):
    """maximise c.u s.t. A u <= b, u >= 0, b >= 0. Returns (opt, u)."""
    m, n = len(A), len(A[0])
    T = [[Fraction(v) for v in A[r]] + [Fraction(1 if j == r else 0) for j in range(m)]
         + [Fraction(b[r])] for r in range(m)]
    z = [Fraction(-v) for v in c] + [Fraction(0)] * m + [Fraction(0)]
    basis = [n + r for r in range(m)]
    while True:
        piv_c = None
        for j in range(n + m):
            if z[j] < 0:
                piv_c = j
                break
        if piv_c is None:
            break
        best = None
        piv_r = None
        for r in range(m):
            a = T[r][piv_c]
            if a > 0:
                ratio = T[r][-1] / a
                if best is None or ratio < best or (ratio == best and basis[r] < basis[piv_r]):
                    best = ratio
                    piv_r = r
        if piv_r is None:
            raise ValueError("unbounded")
        p = T[piv_r][piv_c]
        T[piv_r] = [v / p for v in T[piv_r]]
        for r in range(m):
            if r != piv_r and T[r][piv_c] != 0:
                f = T[r][piv_c]
                T[r] = [a - f * bb for a, bb in zip(T[r], T[piv_r])]
        if z[piv_c] != 0:
            f = z[piv_c]
            z = [a - f * bb for a, bb in zip(z, T[piv_r])]
        basis[piv_r] = piv_c
    u = [Fraction(0)] * n
    for r in range(m):
        if basis[r] < n:
            u[basis[r]] = T[r][-1]
    return z[-1], u


def game_value(M):
    """v = min_x max_k (M x)_k over the simplex, exactly; returns (v, x)."""
    cmin = min(min(r) for r in M)
    shift = 1 - cmin
    Mp = [[v + shift for v in r] for r in M]
    opt, u = simplex_max(Mp, [1] * len(Mp), [1] * len(Mp[0]))
    vp = 1 / opt
    x = [ui * vp for ui in u]
    return vp - shift, x


def evaluate(gens, n):
    F = closure(gens)
    F.discard(0)
    if not F:
        return None
    M, cols = game_matrix(F, n)
    v, x = game_value(M)
    return v, F, x, cols


def main():
    global DIAG
    seed, nmin, nmax, restarts, steps = map(int, sys.argv[1:6])
    if len(sys.argv) > 6:
        DIAG = Fraction(sys.argv[6])
    rng = random.Random(seed)
    best_overall = None
    for r in range(restarts):
        n = rng.randint(nmin, nmax)
        full = (1 << n) - 1
        ng = rng.randint(2, 2 * n)
        p = rng.uniform(0.2, 0.6)
        gens = []
        for _ in range(ng):
            s = 0
            for i in range(n):
                if rng.random() < p:
                    s |= 1 << i
            if s:
                gens.append(s)
        if not gens:
            gens = [1]
        res = evaluate(gens, n)
        cur = res[0]
        for _ in range(steps):
            g2 = list(gens)
            mv = rng.random()
            if mv < 0.4 and len(g2) > 1:
                g2.pop(rng.randrange(len(g2)))
            elif mv < 0.8:
                g2.append(rng.randint(1, full))
            else:
                j = rng.randrange(len(g2))
                g2[j] ^= 1 << rng.randrange(n)
                if g2[j] == 0:
                    g2.pop(j)
                if not g2:
                    continue
            res2 = evaluate(g2, n)
            if res2 is None:
                continue
            val = res2[0]
            if val <= cur:
                gens, cur, res = g2, val, res2
            if res2[0] < 0:
                print("COUNTEREXAMPLE n=%d gens=%s v=%s" % (n, g2, res2[0]))
                print("F=", sorted(res2[1]), "x=", res2[2], "cols=", res2[3])
                return
        if best_overall is None or cur < best_overall[0]:
            best_overall = (cur, n, gens, res[0], len(res[1]))
        if r % 20 == 0:
            print("restart", r, "n", n, "v/|F|", float(cur), "best", float(best_overall[0]),
                  best_overall[1], best_overall[2], flush=True)
    print("no counterexample; best v/|F| =", best_overall)


if __name__ == "__main__":
    main()
