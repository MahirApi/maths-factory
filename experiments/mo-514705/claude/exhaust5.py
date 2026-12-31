"""mo-514705: exhaustive check of EVERY union-closed family on [n] (n <= 5), claude, round 2.

Enumerates all union-closed families F on [n] containing the empty set (the empty set never
matters for m >= 1). Count check: these are dual to Moore families, 2480 for n = 4 and
1385552 for n = 5 (OEIS A102896).

For m >= 1 write gap_k(x) = sum over m-sets B not containing k of
    prod_{i in B} x_i * (2 N_{B+k} - N_B),     N_C = #{A in F : C subset of A}.
(Each A with k in A contributes e_m(A - k); each A without k contributes e_m(A); sorting
by B gives N_{B+k} - (N_B - N_{B+k}).)  All coefficients >= 0 for one k  ("k is
m-universal") gives gap_k >= 0 for every x >= 0: the claim holds for F at that m.

Families with no m-universal element:
  m = 1: exact LP game value (lp_m1.game_value, Fraction simplex); a counterexample exists
         iff the value is < 0.
  m >= 2: numeric search for x >= 0 with max_k gap_k(x) < 0 (random restarts + local moves,
         deterministic seed), and the candidate is printed if found.

Usage: python exhaust5.py <n> [mmax]
"""
import sys
import random
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from lp_m1 import game_value  # noqa: E402


def families(n):
    """All union-closed families on [n] containing 0, as indicator ints over 2^n masks."""
    S = 1 << n
    out = []
    stack = [(1, 1, [0], 0)]  # (next mask, indicator, members, forced)
    while stack:
        s, ind, mem, forced = stack.pop()
        if s == S:
            out.append(ind)
            continue
        # include s
        nf = forced
        for t in mem:
            u = s | t
            if u != s:
                nf |= 1 << u
        stack.append((s + 1, ind | (1 << s), mem + [s], nf))
        if not (forced >> s & 1):
            stack.append((s + 1, ind, mem, forced))
    return out


def main():
    n = int(sys.argv[1])
    mmax = int(sys.argv[2]) if len(sys.argv) > 2 else n - 1
    S = 1 << n
    sup = [0] * S  # sup[C] = indicator of masks containing C
    for C in range(S):
        v = 0
        for A in range(S):
            if A & C == C:
                v |= 1 << A
        sup[C] = v
    fams = families(n)
    print("n=%d union-closed families containing the empty set: %d" % (n, len(fams)), flush=True)
    msets = {m: [sum(1 << i for i in c) for c in combinations(range(n), m)] for m in range(1, n)}
    rng = random.Random(12345)
    for m in range(1, mmax + 1):
        bad = []
        for ind in fams:
            ok = False
            for k in range(n):
                kb = 1 << k
                good = True
                for B in msets[m]:
                    if B & kb:
                        continue
                    NB = (ind & sup[B]).bit_count()
                    if NB and 2 * (ind & sup[B | kb]).bit_count() < NB:
                        good = False
                        break
                if good:
                    ok = True
                    break
            if not ok:
                bad.append(ind)
        print("m=%d: families with no m-universal element: %d" % (m, len(bad)), flush=True)
        worst = None
        for ind in bad:
            # coefficient table c[k][B]
            coef = []
            for k in range(n):
                kb = 1 << k
                row = []
                for B in msets[m]:
                    if B & kb:
                        continue
                    NB = (ind & sup[B]).bit_count()
                    c = 2 * (ind & sup[B | kb]).bit_count() - NB
                    if c:
                        row.append((B, c))
                coef.append(row)
            if m == 1:
                M = [[Fraction(0)] * n for _ in range(n)]
                for k in range(n):
                    for B, c in coef[k]:
                        M[k][B.bit_length() - 1] = Fraction(c)
                v, x = game_value(M)
                if worst is None or v < worst[0]:
                    worst = (v, ind)
                if v < 0:
                    print("COUNTEREXAMPLE m=1 F=", [A for A in range(S) if ind >> A & 1], "x=", x)
                    return
            else:
                # exact certificate: y on k with sum_k y_k c_k(B) >= 0 for every m-set B
                # (game value over the k x B coefficient matrix >= 0) => max_k gap_k >= 0.
                cols = [B for B in msets[m]]
                Mk = [[Fraction(0)] * len(cols) for _ in range(n)]
                for k in range(n):
                    for B, c in coef[k]:
                        Mk[k][cols.index(B)] = Fraction(c)
                # game_value(M) = min over column mixtures of the max row; with rows B,
                # columns k and entries -c_k(B) this is -(max_y min_B sum_k y_k c_k(B)).
                gv2, _ = game_value([[-v for v in col] for col in zip(*Mk)])
                cert = -gv2  # = max_y min_B sum_k y_k c_k(B)
                print("  m=%d F=%s certificate value %s" % (
                    m, [A for A in range(S) if ind >> A & 1], cert), flush=True)
                if cert >= 0:
                    continue

                def val(x):
                    best = None
                    for k in range(n):
                        g = 0.0
                        for B, c in coef[k]:
                            p = c
                            for i in range(n):
                                if B >> i & 1:
                                    p *= x[i]
                            g += p
                        if best is None or g > best:
                            best = g
                    return best
                bestv = None
                for _ in range(30):
                    x = [rng.random() ** 3 for _ in range(n)]
                    s = sum(x)
                    x = [t / s for t in x]
                    cur = val(x)
                    step = 0.3
                    for _ in range(300):
                        y = [max(0.0, t + rng.gauss(0, step)) for t in x]
                        s = sum(y)
                        if s == 0:
                            continue
                        y = [t / s for t in y]
                        vy = val(y)
                        if vy < cur:
                            x, cur = y, vy
                        else:
                            step *= 0.98
                        if cur < -1e-9:
                            break
                    if bestv is None or cur < bestv[0]:
                        bestv = (cur, x)
                    if cur < -1e-9:
                        break
                if worst is None or bestv[0] < worst[0]:
                    worst = (bestv[0], ind)
                if bestv[0] < -1e-9:
                    print("CANDIDATE m=%d F=" % m, [A for A in range(S) if ind >> A & 1],
                          "x=", bestv[1], "max gap=", bestv[0], flush=True)
                    return
        if worst is not None:
            print("m=%d: worst value among them %s, F=%s" % (
                m, worst[0], [A for A in range(S) if worst[1] >> A & 1]), flush=True)


if __name__ == "__main__":
    main()
