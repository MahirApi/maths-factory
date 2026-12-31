"""Full check of the hypothesis H_m = A_{m+1} + q B_{m+1} >= 0 for small m.

A_k and B_k are proper rational functions whose poles are at odd-order roots of unity;
away from q = 1 all poles are simple (pole order at a primitive d-th root, d odd > 1, is
#{odd j in denominator : d | j} - #{i in numerator range : d | i} <= 1), A_k has a simple
pole at q = 1 and B_k a double one.  With L = lcm(1,3,...,2m+3), R = H_m (1 - q^L) then has
only a simple pole at q = 1 and degree <= L - 1 as a rational function, so
R = poly of degree <= L-1 + c/(1-q), i.e. H[i] - H[i-L] = c for every i >= L.
Hence H_m >= 0 everywhere iff c >= 0 and H >= 0 on [0, L).
We compute 2L+5 coefficients exactly, confirm the constant difference, and check one
full period. Also prints the witness coefficient of C_{6,12} at q^41.
Usage: python hyp_period.py [MMAX]   (default 6; m=6 takes about a minute)
"""
import sys
from math import gcd

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6


def lcm(a, b):
    return a * b // gcd(a, b)


def mul_1mqk(f, k):
    g = f[:]
    for i in range(len(f) - 1, k - 1, -1):
        g[i] -= f[i - k]
    return g


def div_1mqk(f, k):
    g = f[:]
    for i in range(k, len(g)):
        g[i] += g[i - k]
    return g


def A(m, N):
    f = [0] * (N + 1)
    f[0] = 1
    for j in range(1, m):
        f = mul_1mqk(f, 2 * j)
    for j in range(1, m + 1):
        f = div_1mqk(f, 2 * j - 1)
    return f


def B(m, N):
    f = [0] * (N + 1)
    f[0] = 1
    for j in range(2, m + 1):
        f = mul_1mqk(f, 2 * j)
    for j in range(1, m + 2):
        f = div_1mqk(f, 2 * j - 1)
    return f


def pole_orders_ok(m):
    # simple poles only, at odd-order roots of unity, for A_{m+1} and B_{m+1}
    k = m + 1
    for d in range(2, 2 * k + 4):
        den_a = sum(1 for j in range(1, k + 1) if (2 * j - 1) % d == 0)
        num_a = sum(1 for j in range(1, k) if (2 * j) % d == 0)
        den_b = sum(1 for j in range(1, k + 2) if (2 * j - 1) % d == 0)
        num_b = sum(1 for j in range(2, k + 1) if (2 * j) % d == 0)
        if den_a - num_a > 1 or den_b - num_b > 1:
            return False
    return True


for m in range(2, MMAX + 1):
    L = 1
    for j in range(1, m + 3):
        L = lcm(L, 2 * j - 1)
    N = 2 * L + 5
    a = A(m + 1, N)
    b = B(m + 1, N)
    H = [a[i] + (b[i - 1] if i else 0) for i in range(N + 1)]
    # B_{m+1} has a double pole at q = 1, so H[i] = alpha*i + (periodic part):
    # H[i+L] - H[i] is a constant delta for all i >= 0.  If delta >= 0 and
    # H >= 0 on one period [0, L), then H >= 0 everywhere.
    diffs = set(H[i + L] - H[i] for i in range(L + 5))
    mn = min(H[:L])
    print("m=%d L=%d simple_poles_away_from_1=%s H[i+L]-H[i] values=%s min_coeff_over_[0,L)=%d (at degree %d)"
          % (m, L, pole_orders_ok(m), sorted(diffs), mn, H.index(mn)))

# witness: C_{6,12} coefficient at q^41
N = 60
am, bm = A(6, N), B(6, N)
t1 = div_1mqk(mul_1mqk(am, 24), 25)
sb = [0] + bm[:-1]
t2 = div_1mqk(mul_1mqk(sb, 26), 27)
c = [x + y for x, y in zip(t1, t2)]
print("C_{6,12} coefficients 0..60:", c)
print("coefficient of q^41:", c[41])
