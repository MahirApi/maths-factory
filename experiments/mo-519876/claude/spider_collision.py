"""Collision probability of the uniform-leaf-deletion survivor on an equal-arm spider.

Usage: python experiments/mo-519876/claude/spider_collision.py [m L ...]

Spider S(m, L): a centre c with m arms, each a path of L further vertices (n = mL + 1).
Embed the jump chain in continuous time: every current leaf is deleted at rate 1.
While >= 2 arms are non-empty the leaves are exactly the arm ends, so the m arms are eaten
by independent rate-1 Poisson processes. When the second-to-last arm dies (time tau) the
rest is a path c, a_1..a_R, whose survivor sits at distance Bin(R, 1/2) from c. Hence

  P(R = r) = m (m-1) * int pois(L-r; t) G(t)^(m-2) pois(L-1; t) dt,   1 <= r <= L,

with G(t) = P(Gamma(L,1) <= t) and pois(k; t) = e^-t t^k / k!.
pi(c) = sum_r P(R=r) 2^-r, pi(arm vertex at depth p) = (1/m) sum_r P(R=r) C(r,p) 2^-r.

The integral is done numerically (Simpson / trapezoid on a grid), so this is a floating-point
check, NOT a proof. Validated against exact rational enumeration for small m, L.
The path value col(P_n) = C(2N, N) / 4^N with N = n - 1 is computed with lgamma.
"""
import math
import sys
from fractions import Fraction
from functools import lru_cache


def exact_R_dist(m, L):
    @lru_cache(maxsize=None)
    def dist(state):
        nz = [i for i, x in enumerate(state) if x > 0]
        if len(nz) <= 1:
            r = state[nz[0]] if nz else 0
            return {r: Fraction(1)}
        out = {}
        for i in nz:
            s = list(state)
            s[i] -= 1
            for r, p in dist(tuple(sorted(s))).items():
                out[r] = out.get(r, 0) + p / len(nz)
        return out
    return dist(tuple([L] * m))


def col_from_R(m, L, PR):
    """PR: dict r -> prob. Returns collision probability (float)."""
    pc = sum(p * 0.5 ** r for r, p in PR.items())
    rmax = max(PR)
    q = [0.0] * (rmax + 1)  # q[p] = pi(c) for p = 0, else m * pi(one arm vertex at depth p)
    for r, pr in PR.items():
        if pr < 1e-16:
            continue
        lo = max(0, int(r / 2 - 10 * math.sqrt(r) - 5))
        hi = min(r, int(r / 2 + 10 * math.sqrt(r) + 5))
        base = math.lgamma(r + 1) - r * math.log(2)
        for p_ in range(lo, hi + 1):
            q[p_] += pr * math.exp(base - math.lgamma(p_ + 1) - math.lgamma(r - p_ + 1))
    tot = q[0] * q[0] + sum((x / m) ** 2 * m for x in q[1:])
    return tot, q[0]


def lpois(k, t):
    return -t + k * math.log(t) - math.lgamma(k + 1)


def gammp(a, x):
    """Regularized lower incomplete gamma P(a, x) (Numerical Recipes: series / Lentz CF)."""
    if x <= 0:
        return 0.0
    lpre = -x + a * math.log(x) - math.lgamma(a)
    if x < a + 1:
        ap, s, d = a, 1.0 / a, 1.0 / a
        for _ in range(100000):
            ap += 1
            d *= x / ap
            s += d
            if abs(d) < abs(s) * 3e-16:
                break
        return s * math.exp(lpre)
    b = x + 1 - a
    c = 1e300
    d = 1.0 / b
    hh = d
    for i in range(1, 100000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        if abs(d) < 1e-300:
            d = 1e-300
        c = b + an / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1.0 / d
        de = d * c
        hh *= de
        if abs(de - 1) < 3e-16:
            break
    return 1.0 - math.exp(lpre) * hh


def numeric_R_dist(m, L, steps_per_sigma=400, width=14.0):
    sig = math.sqrt(L)
    lo = max(1e-9, L - width * sig)
    hi = L + width * sig
    h = sig / steps_per_sigma
    npts = int((hi - lo) / h) + 1
    if npts % 2 == 0:
        npts += 1  # odd number of points for Simpson
    ts = [lo + i * h for i in range(npts)]
    g = [math.exp(lpois(L - 1, t)) for t in ts]
    w = []
    for i in range(npts):
        if g[i] < 1e-30:
            w.append(0.0)
            continue
        G = gammp(L, ts[i])
        w.append(m * (m - 1) * (G ** (m - 2)) * g[i])
    wmax = max(w)
    rmax = min(L, int(60 * sig / math.sqrt(max(1.0, math.log(m)))) + 50)
    PR = [0.0] * (rmax + 1)
    for i in range(npts):
        if w[i] < 1e-18 * wmax:
            continue
        t = ts[i]
        sw = 1.0 if i in (0, npts - 1) else (4.0 if i % 2 else 2.0)
        coef = h / 3.0 * w[i] * sw
        # pois(L-r; t) for r = 1..rmax via downward recurrence pois(k-1) = pois(k) * k / t
        val = math.exp(lpois(L - 1, t))
        for r in range(1, rmax + 1):
            PR[r] += coef * val
            k = L - r
            if k <= 0:
                break
            val *= k / t
    return {r: PR[r] for r in range(1, rmax + 1) if PR[r] > 0}


def col_path(N):
    return math.exp(math.lgamma(2 * N + 1) - 2 * math.lgamma(N + 1) - N * math.log(4))


def main():
    # validation
    for m, L in [(3, 6), (4, 5), (5, 4)]:
        ex = exact_R_dist(m, L)
        exf = {r: float(p) for r, p in ex.items()}
        nu = numeric_R_dist(m, L)
        ce, _ = col_from_R(m, L, exf)
        cn, _ = col_from_R(m, L, nu)
        print(f"validate m={m} L={L}: exact col {ce:.10f}  numeric col {cn:.10f}  "
              f"total mass numeric {sum(nu.values()):.10f}")
    args = [int(a) for a in sys.argv[1:]]
    if not args:
        args = [16, 17363, 324, 2250000]
    for j in range(0, len(args), 2):
        m, L = args[j], args[j + 1]
        PR = numeric_R_dist(m, L, steps_per_sigma=(60 if L > 10 ** 5 else 200))
        c, pc = col_from_R(m, L, PR)
        cp = col_path(m * L)
        print(f"spider m={m} L={L} n={m*L+1}: mass {sum(PR.values()):.12f} pi(c) {pc:.3e} "
              f"col(spider) {c:.6e} col(path) {cp:.6e} ratio {c/cp:.6f}")


if __name__ == "__main__":
    main()
