"""Probe for OEIS A404070 (scout, claude-opus-5-5, 2027-01-02).

A404070: k such that tau(k) >= M(k)/2, where M(k) = max_{m <= k} tau(m).
Comment checked here: "It seems that the last odd term in the sequence is
a(1759) = 45045, and that all subsequent terms are even."

Part 1: direct sieve up to N1 = 10^6: count terms, confirm a(1759) = 45045 and
        that no odd term lies in (45045, N1].
Part 2: odd tau-records up to 10^18 versus tau-records (all integers): for every
        odd k > 45045 below 10^18, 2*tau(k) < M(k).  (If k is odd and v <= k is the
        last odd tau-record, then tau(k) <= tau(v) and M(k) >= M(v).)
Part 3: the reduction.  If odd k has a prime factor q >= 17, or 13^2, 11^2, 7^3,
        5^7 or 3^4 divides k, then some m = k * 2^x / q^f <= k has tau(m) > 2 tau(k).
        The remaining odd k are 3^a 5^b 7^c 11^d 13^e with a<=3, b<=6, c<=2,
        d<=1, e<=1 (336 numbers); each one above 45045 is checked directly.
Standard library only.  Runtime: about 10 s.
"""
import bisect
import math

N1 = 10**6

# ---------- Part 1: sieve ----------
tau = [0] * (N1 + 1)
for d in range(1, N1 + 1):
    for m in range(d, N1 + 1, d):
        tau[m] += 1
terms = []
M = 0
for k in range(1, N1 + 1):
    M = max(M, tau[k])
    if 2 * tau[k] >= M:
        terms.append(k)
odd_terms = [k for k in terms if k % 2]
print("Part 1: terms <= 10^6:", len(terms))
print("  a(1759) =", terms[1758], "; largest odd term <= 10^6:", odd_terms[-1])
print("  first 20 terms:", terms[:20])
assert terms[1758] == 45045 and odd_terms[-1] == 45045

# ---------- Part 2: records up to 10^18 ----------
LIM = 10**18
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]


def candidates(primes, lim):
    """All products of the given primes with nonincreasing exponents (these
    contain every tau-record), with their tau."""
    out = []

    def rec(i, maxe, val, t):
        out.append((val, t))
        if i == len(primes):
            return
        v = val
        for e in range(1, maxe + 1):
            v *= primes[i]
            if v > lim:
                break
            rec(i + 1, e, v, t * (e + 1))

    rec(0, 200, 1, 1)
    out.sort()
    return out


def records(c):
    r, best = [], 0
    for v, t in c:
        if t > best:
            best = t
            r.append((v, t))
    return r


R = records(candidates(PR, LIM))
O = records(candidates(PR[1:], LIM))
Rv = [v for v, _ in R]


def Mof(x):
    return R[bisect.bisect_right(Rv, x) - 1][1]


worst = min((Mof(v) / (2 * t), v, t, Mof(v)) for v, t in O if v > 45045)
print("Part 2: odd tau-records up to 10^18:", len(O))
print("  smallest M(v)/(2 tau(v)) over odd records v > 45045:", worst)
assert worst[0] > 1
assert all(2 * t < Mof(v) for v, t in O if v > 45045)


# ---------- Part 3: reduction ----------
def best_x(q, f):
    """largest x with 2^x <= q^f"""
    x = 0
    while 2 ** (x + 1) <= q ** f:
        x += 1
    return x


# prime q >= 17 to any power f >= 1: x >= 4f >= 2f + 2
for q in (17, 19, 23):
    for f in range(1, 40):
        assert best_x(q, f) + 1 > 2 * (f + 1)
# 13^e, e>=2 ; 11^d, d>=2 ; 7^c, c>=3 ; 5^b, b>=7: replace the whole prime power
for q, f0 in ((13, 2), (11, 2), (7, 3), (5, 7)):
    for f in range(f0, 200):
        assert best_x(q, f) + 1 > 2 * (f + 1), (q, f)
# 3^a, a>=4: replace 3^2 by 2^3 (8 <= 9): ratio 4 (a-1)/(a+1) > 2 iff a > 3
for a in range(4, 200):
    assert 4 * (a - 1) > 2 * (a + 1)

remaining = []
for a in range(4):
    for b in range(7):
        for c in range(3):
            for d in range(2):
                for e in range(2):
                    k = 3**a * 5**b * 7**c * 11**d * 13**e
                    t = (a + 1) * (b + 1) * (c + 1) * (d + 1) * (e + 1)
                    remaining.append((k, t))
print("Part 3: remaining odd shapes:", len(remaining),
      "; above 45045:", sum(1 for k, _ in remaining if k > 45045),
      "; largest:", max(remaining)[0])
for k, t in remaining:
    if k > 45045:
        assert 2 * t < Mof(k), (k, t, Mof(k))
print("  every remaining k > 45045 has 2*tau(k) < M(k)")
print("  45045: tau =", tau[45045], " M =", max(tau[1:45046]))
