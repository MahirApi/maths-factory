"""Probe for arXiv 2612.29742, Conjecture 6.6.

Abar(G; x, -1) = (1/n!) * sum over labellings lam of det(x I + s B_lam), s^2 = -1,
where B_lam is the skew-adjacency matrix of the acyclic orientation given by lam
(edge i<j oriented from lower to higher label: entry +s at (i,j), -s at (j,i)).
By Theorem 6.3 of the paper this equals
    sum over families C of vertex-disjoint EVEN cycles of prod z*_k * M(G - C; x, -1),
with z*_k = 2 t_{k-1} w2^{k/2}, tanh x = sum t_N x^N.
Conjecture 6.6: Abar(G; x, -1) has only real roots for every graph G.

This script:
 1. cross-checks the cycle formula against the direct average over labellings
    (complex floating point, all graphs on <= 5 vertices, random ones on 6);
 2. tests real-rootedness (exact Sturm sequences over Fractions) for structured
    families and random graphs on 8..11 vertices.
Standard library only, deterministic (fixed seed).
"""
import itertools
import random
import sys
from fractions import Fraction
from functools import lru_cache

# ---------- tanh coefficients ----------
def tanh_coeffs(N):
    # t' = 1 - t^2, t(0)=0
    t = [Fraction(0)] * (N + 1)
    for n in range(N):
        # coefficient of x^n in 1 - t^2
        sq = sum(t[i] * t[n - i] for i in range(n + 1))
        c = (1 if n == 0 else 0) - sq
        t[n + 1] = c / (n + 1)
    return t

T = tanh_coeffs(40)
W2 = -1

def zstar(k):
    return 2 * T[k - 1] * Fraction(W2) ** (k // 2)

# ---------- polynomials as lists of Fractions (index = power of x) ----------
def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def pscale(a, c):
    return [c * v for v in a]

def pshift(a):  # multiply by x
    return [Fraction(0)] + a

def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

# ---------- Abar via bitmask recursion ----------
def make_abar(n, adj):
    # adj: list of bitmasks
    @lru_cache(maxsize=None)
    def F(S):
        if S == 0:
            return (Fraction(1),)
        v = (S & -S).bit_length() - 1
        rest = S & ~(1 << v)
        res = pshift(list(F(rest)))
        # v matched to neighbour u
        nb = adj[v] & rest
        while nb:
            u = (nb & -nb).bit_length() - 1
            nb &= nb - 1
            res = padd(res, pscale(list(F(rest & ~(1 << u))), Fraction(W2)))
        # v on an even cycle inside S (count each cycle once: two directions)
        cyc = {}
        def dfs(cur, visited, length):
            nbs = adj[cur] & S
            if length >= 3 and length % 2 == 0 and (nbs >> v) & 1 and length >= 4:
                pass
            # extend
            m = nbs & ~visited
            while m:
                w = (m & -m).bit_length() - 1
                m &= m - 1
                nv = visited | (1 << w)
                L = length + 1
                if L >= 4 and L % 2 == 0 and (adj[w] >> v) & 1:
                    cyc[nv] = cyc.get(nv, 0) + 1
                dfs(w, nv, L)
        dfs(v, 1 << v, 1)
        for Cmask, cnt in cyc.items():
            # cnt counts directed closed walks = 2 * (number of distinct cycles on Cmask
            # through v with that vertex set)
            k = bin(Cmask).count("1")
            coef = zstar(k) * Fraction(cnt, 2)
            res = padd(res, pscale(list(F(S & ~Cmask)), coef))
        return tuple(res)
    return F((1 << n) - 1)

# ---------- direct average check (floats) ----------
def det(M):
    n = len(M)
    M = [row[:] for row in M]
    d = 1
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        if abs(M[p][i]) < 1e-14:
            return 0
        if p != i:
            M[i], M[p] = M[p], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n):
                M[r][c] -= f * M[i][c]
    return d

def direct_abar(n, edges, x):
    s = 1j
    tot = 0
    cnt = 0
    for lam in itertools.permutations(range(n)):
        M = [[0j] * n for _ in range(n)]
        for i in range(n):
            M[i][i] = x
        for (a, b) in edges:
            if lam[a] < lam[b]:
                M[a][b] += s; M[b][a] -= s
            else:
                M[b][a] += s; M[a][b] -= s
        tot += det(M)
        cnt += 1
    return tot / cnt

def peval(p, x):
    return sum(float(c) * x ** i for i, c in enumerate(p))

# ---------- Sturm real-root count ----------
def pdivmod(a, b):
    a = trim(a); b = trim(b)
    q = [Fraction(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        c = a[-1] / b[-1]
        d = len(a) - len(b)
        q[d] = c
        for i in range(len(b)):
            a[i + d] -= c * b[i]
        a = trim(a)
    return q, a

def deriv(a):
    return [i * a[i] for i in range(1, len(a))]

def sign_changes(vals):
    vals = [v for v in vals if v != 0]
    return sum(1 for i in range(1, len(vals)) if (vals[i] > 0) != (vals[i - 1] > 0))

def distinct_real_roots(p):
    p = trim(p)
    seq = [p, trim(deriv(p))]
    while seq[-1] and len(seq[-1]) > 1:
        _, r = pdivmod(seq[-2], seq[-1])
        if not r:
            break
        seq.append(pscale(r, -1))
    # sign at +inf: leading coeff * 1; at -inf: leading * (-1)^deg
    at_pinf = [q[-1] for q in seq if q]
    at_minf = [q[-1] * (-1) ** (len(q) - 1) for q in seq if q]
    return sign_changes(at_minf) - sign_changes(at_pinf)

def pgcd(a, b):
    a = trim(a); b = trim(b)
    while b:
        _, r = pdivmod(a, b)
        a, b = b, r
    return a

def real_rooted(p):
    """True iff all roots of p (with multiplicity) are real."""
    p = trim(p)
    deg = len(p) - 1
    total = 0
    cur = p
    # count real roots with multiplicity via square-free decomposition chain
    while len(cur) > 1:
        total += distinct_real_roots(cur)
        g = pgcd(cur, deriv(cur))
        if len(g) <= 1:
            break
        cur = g
    return total == deg, total, deg

# ---------- graphs ----------
def adj_from_edges(n, edges):
    adj = [0] * n
    for a, b in edges:
        adj[a] |= 1 << b; adj[b] |= 1 << a
    return adj

def abar(n, edges):
    return trim(list(make_abar(n, adj_from_edges(n, edges))))

def families():
    out = []
    for m in range(2, 6):
        for k in range(m, 7):
            if m + k <= 11:
                out.append((f"K{m},{k}", m + k, [(i, m + j) for i in range(m) for j in range(k)]))
    for d in (3,):
        n = 2 ** d
        out.append((f"Q{d}", n, [(i, i ^ (1 << b)) for i in range(n) for b in range(d) if i < i ^ (1 << b)]))
    for k in range(4, 11):
        out.append((f"W{k}", k + 1, [(i, (i + 1) % k) for i in range(k)] + [(i, k) for i in range(k)]))
        out.append((f"Fan{k}", k + 1, [(i, i + 1) for i in range(k - 1)] + [(i, k) for i in range(k)]))
    for a in range(2, 5):
        for b in range(a, 6):
            if a * b <= 12:
                E = []
                for i in range(a):
                    for j in range(b):
                        v = i * b + j
                        if j + 1 < b: E.append((v, v + 1))
                        if i + 1 < a: E.append((v, v + b))
                out.append((f"Grid{a}x{b}", a * b, E))
    # Petersen
    P = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    out.append(("Petersen", 10, P))
    # complete multipartite small
    for parts in [(2, 2, 2), (2, 2, 2, 2), (3, 3, 3), (2, 2, 3), (1, 3, 3), (2, 3, 4), (1, 1, 4, 4)]:
        n = sum(parts); lab = []
        for p_i, p in enumerate(parts):
            lab += [p_i] * p
        E = [(i, j) for i in range(n) for j in range(i + 1, n) if lab[i] != lab[j]]
        out.append((f"K{parts}", n, E))
    # cycles with chords, prisms, Mobius ladders
    for k in range(3, 6):
        n = 2 * k
        E = [(i, (i + 1) % k) for i in range(k)] + [(k + i, k + (i + 1) % k) for i in range(k)] + [(i, k + i) for i in range(k)]
        out.append((f"Prism{k}", n, E))
        E = [(i, (i + 1) % n) for i in range(n)] + [(i, i + k) for i in range(k)]
        out.append((f"Mobius{k}", n, E))
    return out

def main():
    # 1. cross-check formula vs direct average
    rng = random.Random(12345)
    worst = 0.0
    checked = 0
    for n in range(2, 6):
        pairs = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            E = [pairs[i] for i in range(len(pairs)) if (mask >> i) & 1]
            p = abar(n, E)
            for x in (0.37, 1.3, -2.1):
                d = direct_abar(n, E, x)
                worst = max(worst, abs(d - peval(p, x)))
            checked += 1
    for _ in range(15):
        n = 6
        pairs = list(itertools.combinations(range(n), 2))
        E = [e for e in pairs if rng.random() < 0.6]
        p = abar(n, E)
        for x in (0.37, 1.3):
            worst = max(worst, abs(direct_abar(n, E, x) - peval(p, x)))
        checked += 1
    print(f"cross-check: {checked} graphs, max |direct - formula| = {worst:.2e}")
    C4 = abar(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    print("Abar(C4) coefficients:", [str(c) for c in C4])

    # 2. families
    bad = []
    for name, n, E in families():
        p = abar(n, E)
        ok, tot, deg = real_rooted(p)
        if not ok:
            bad.append((name, n, E, p))
            print("NON-REAL-ROOTED:", name, tot, deg, [str(c) for c in p])
    print("families done; bad:", len(bad))

    # 3. random graphs
    count = 0
    for n in range(8, 12):
        trials = {8: 3000, 9: 1500, 10: 600, 11: 200}[n]
        for _ in range(trials):
            prob = rng.choice([0.3, 0.45, 0.6, 0.75])
            pairs = list(itertools.combinations(range(n), 2))
            E = [e for e in pairs if rng.random() < prob]
            p = abar(n, E)
            ok, tot, deg = real_rooted(p)
            count += 1
            if not ok:
                print("NON-REAL-ROOTED random:", n, E, tot, deg, [str(c) for c in p])
                bad.append(("rand", n, E, p))
                if len(bad) > 5:
                    break
        print(f"random n={n} done, total tested {count}, bad {len(bad)}")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
