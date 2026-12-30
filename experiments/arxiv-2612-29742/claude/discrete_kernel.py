"""Discrete-label version of the Borcea-Branden route to Conjecture 6.6 (arXiv 2612.29742).

For labels u in {1..N}^V chosen i.i.d. uniformly (ties allowed, giving entry 0), let
  q_N(x) = E_u det(x I + i B_u),  B_u[a][b] = A[a][b] * sign(u_b - u_a).
Checks, by exact rational arithmetic:
 1. q_N equals the cycle formula with cycle weights P_N(m) = tr(Theta^m),
    Theta = (i/N) * sign(k - j) (an N x N Hermitian matrix), i.e. q_N = eta(xI, theta_1 A, ...)
    with theta the eigenvalues of Theta.  (Brute force over all N^n label vectors.)
 2. q_N is real-rooted (exact Sturm count with multiplicity).
 3. q_N -> Abar(G; x, -1) as N grows (Abar from the cycle formula with p_2 = 1, p_4 = 1/3, ...).
Point: this route needs no spectral theory of the integral kernel and no zeta values;
the limit uses only P(ties) -> 0.

Standard library only, deterministic (seed 7). Runtime: about a minute.
"""
import itertools
import math
import random
from fractions import Fraction as F

from mixed_det_check import cycle_formula, det, sturm_real_root_count_ok

random.seed(7)


def sgn(a):
    return (a > 0) - (a < 0)


def q_brute(A, N):
    """Coefficients (low degree first) of E_u det(xI + iB_u), via principal minors."""
    n = len(A)
    subsets = {k: list(itertools.combinations(range(n), k)) for k in range(0, n + 1, 2)}
    coef = [F(0)] * (n + 1)
    for u in itertools.product(range(N), repeat=n):
        B = [[A[a][b] * sgn(u[b] - u[a]) for b in range(n)] for a in range(n)]
        for k, Ss in subsets.items():
            s = 0
            for S in Ss:
                if k == 0:
                    s += 1
                else:
                    s += det([[B[a][b] for b in S] for a in S])
            # i^k with k even = (-1)^(k/2)
            coef[n - k] += (-1) ** (k // 2) * s
    tot = N ** n
    return [c / tot for c in coef]


def trace_weights(N, mmax):
    """P_N(m) = tr(Theta^m), Theta = (i/N) sign(k-j); zero for odd m."""
    S = [[F(sgn(k - j)) for k in range(N)] for j in range(N)]
    P = [[F(int(j == k)) for k in range(N)] for j in range(N)]
    out = {}
    for m in range(1, mmax + 1):
        P = [[sum(P[j][l] * S[l][k] for l in range(N)) for k in range(N)] for j in range(N)]
        tr = sum(P[j][j] for j in range(N))
        if m % 2:
            assert tr == 0
            out[m] = F(0)
        else:
            out[m] = (-1) ** (m // 2) * tr / F(N) ** m
    return out


def tanh_weights(mmax):
    B = [F(0)] * (mmax + 1)
    B[0] = F(1)
    for k in range(1, mmax + 1):
        B[k] = -sum(math.comb(k + 1, j) * B[j] for j in range(k)) / (k + 1)
    return {m: (abs(F(2 ** m * (2 ** m - 1)) * B[m] / math.factorial(m)) if m % 2 == 0 else F(0))
            for m in range(1, mmax + 1)}


def strip(p):
    p = p[:]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def graph(n, edges):
    A = [[F(0)] * n for _ in range(n)]
    for a, b in edges:
        A[a][b] = A[b][a] = F(1)
    return A


def main():
    graphs = [
        ("C4", graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])),
        ("K4", graph(4, [(a, b) for a in range(4) for b in range(a + 1, 4)])),
        ("K23", graph(5, [(a, b) for a in range(2) for b in range(2, 5)])),
        ("C5+chord", graph(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2)])),
    ]
    for t in range(4):
        n = 5
        graphs.append((f"rand{t}", graph(n, [(a, b) for a in range(n) for b in range(a + 1, n)
                                              if random.random() < 0.6])))
    ok = True
    pinf = tanh_weights(12)
    for name, A in graphs:
        n = len(A)
        abar = cycle_formula(A, lambda m: pinf[m])
        for N in range(1, 6 if n <= 4 else 5):
            pw = trace_weights(N, n)
            qb = strip(q_brute(A, N))
            qc = cycle_formula(A, lambda m: pw[m])
            same = qb == qc
            rr = sturm_real_root_count_ok(qb)
            ok &= same and rr
            print(f"{name:9s} N={N}  brute==cycle:{same}  real-rooted:{rr}  q_N={[str(c) for c in qb]}")
        print(f"{name:9s} Abar = {[str(c) for c in abar]}")
    # convergence of the weights P_N(m) -> p_m (no brute force needed)
    for N in (10, 20, 40):
        pw = trace_weights(N, 8)
        print(f"N={N:4d}  " + "  ".join(f"P({m})={float(pw[m]):.6f}/p={float(pinf[m]):.6f}"
                                        for m in (2, 4, 6, 8)))
    print("ALL OK" if ok else "FAILURE")


if __name__ == "__main__":
    main()
