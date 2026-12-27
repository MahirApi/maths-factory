"""Probe for the comment on OEIS A394710: "12 seems to be the only number, for which the
sum of d(divisors of n), number of divisors, is equal to the number itself", i.e. the only
n with sum_{d | n, d < n} tau(d) = n (the example in the entry: 1+2+2+3+4 = 12).

Sieve check for n <= NMAX.  Runtime: about 12 s.
"""
NMAX = 2 * 10**6

tau = [0] * (NMAX + 1)
for d in range(1, NMAX + 1):
    for m in range(d, NMAX + 1, d):
        tau[m] += 1
F = [0] * (NMAX + 1)          # F(n) = sum_{d | n} tau(d)
for d in range(1, NMAX + 1):
    t = tau[d]
    for m in range(d, NMAX + 1, d):
        F[m] += t
hits = [n for n in range(1, NMAX + 1) if F[n] - tau[n] == n]
print("n <= %d with sum of tau over proper divisors = n:" % NMAX, hits)
# the bound used in the notes: F(n) <= n except for n in {2,4,6,8,12,24} (and 1)
big = [n for n in range(1, NMAX + 1) if F[n] > n]
print("n with F(n) > n:", big)
