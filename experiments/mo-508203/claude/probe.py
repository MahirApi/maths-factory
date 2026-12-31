"""Probe for MathOverflow 508203 (T. Amdeberhan), standard library only.

A_m(q) = prod_{j=1}^{m-1}(1-q^{2j}) / prod_{j=1}^{m}(1-q^{2j-1})
B_m(q) = prod_{j=2}^{m}(1-q^{2j}) / prod_{j=1}^{m+1}(1-q^{2j-1})
H_m    = A_{m+1} + q B_{m+1}                       (hypothesis)
C_{m,n} = A_m (1-q^{2n})/(1-q^{2n+1}) + q B_m (1-q^{2n+2})/(1-q^{2n+3})
Claim: H_m >= 0 (coefficientwise) implies C_{m,n} >= 0 for all n >= m.
We compute all Taylor coefficients up to degree N exactly (integers).
Usage: python probe.py [N] [MMAX] [NEXTRA]
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
NEXTRA = int(sys.argv[3]) if len(sys.argv) > 3 else 60


def mul_1mqk(f, k):
    """f * (1 - q^k), truncated."""
    g = f[:]
    for i in range(len(f) - 1, k - 1, -1):
        g[i] -= f[i - k]
    return g


def div_1mqk(f, k):
    """f / (1 - q^k), truncated."""
    g = f[:]
    for i in range(k, len(g)):
        g[i] += g[i - k]
    return g


def one():
    f = [0] * (N + 1)
    f[0] = 1
    return f


def A(m):
    f = one()
    for j in range(1, m):
        f = mul_1mqk(f, 2 * j)
    for j in range(1, m + 1):
        f = div_1mqk(f, 2 * j - 1)
    return f


def B(m):
    f = one()
    for j in range(2, m + 1):
        f = mul_1mqk(f, 2 * j)
    for j in range(1, m + 2):
        f = div_1mqk(f, 2 * j - 1)
    return f


def shift(f):
    return [0] + f[:-1]


def add(f, g):
    return [a + b for a, b in zip(f, g)]


def negs(f):
    return [i for i, c in enumerate(f) if c < 0]


for m in range(2, MMAX + 1):
    H = add(A(m + 1), shift(B(m + 1)))
    hn = negs(H)
    Am, Bm = A(m), B(m)
    bad = []
    for n in range(m, m + NEXTRA + 1):
        t1 = div_1mqk(mul_1mqk(Am, 2 * n), 2 * n + 1)
        t2 = div_1mqk(mul_1mqk(shift(Bm), 2 * n + 2), 2 * n + 3)
        c = add(t1, t2)
        cn = negs(c)
        if cn:
            bad.append((n, cn[:5], [c[i] for i in cn[:5]]))
    print("m=%d hypothesis_nonneg=%s (first neg degrees %s); n in [%d,%d] failures: %s"
          % (m, not hn, hn[:5], m, m + NEXTRA, bad[:4]))
