"""Probe for OEIS A367175: a(n) = Sum_{d|n} (-1)^[d prime] * d = sigma(n) - 2*sopf(n).

Conjecture (Peter Luschny, 2023): {k : a(k) divides sigma(k)} = {1, 2, 3, 6, 14, 15, 35}.

Checks, for 1 <= k <= N:
  * a(k) from the definition (divisor sum) agrees with sigma(k) - 2*sopf(k) for k <= 3000,
    and the first 62 terms match the OEIS data;
  * the set of k with a(k) != 0 and a(k) | sigma(k);
  * whether a(k) = 0 ever happens;
  * the region used by the informal proof: every k with sigma(k) <= 4*sopf(k) (needed when
    a(k) > 0 and sigma(k)/a(k) >= 2) is a prime, 4, 2q or 3q (q prime), or 35; and every k
    with sigma(k) < 2*sopf(k) (needed when a(k) < 0) is a prime.
Run: python experiments/oeis-A367175/claude/probe.py [N]   (default N = 10**6, about 15 s)
"""
import sys, time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
t0 = time.time()
sigma = [0] * (N + 1)
for d in range(1, N + 1):
    for m in range(d, N + 1, d):
        sigma[m] += d
sopf = [0] * (N + 1)
for p in range(2, N + 1):
    if sopf[p] == 0:  # p is prime (no smaller prime factor recorded)
        for m in range(p, N + 1, p):
            sopf[m] += p
DATA = [1, -1, -2, 3, -4, 2, -6, 11, 7, 4, -10, 18, -12, 6, 8, 27, -16, 29, -18, 28, 12, 10, -22,
        50, 21, 12, 34, 38, -28, 52, -30, 59, 20, 16, 24, 81, -36, 18, 24, 76, -40, 72, -42, 58,
        62, 22, -46, 114, 43, 79, 32, 68, -52, 110, 40, 102, 36, 28, -58, 148, -60, 30]
def isprime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
def a_def(n):
    return sum((-1 if isprime(d) else 1) * d for d in range(1, n + 1) if n % d == 0)
assert all(a_def(n) == sigma[n] - 2 * sopf[n] for n in range(1, 3001))
assert [sigma[n] - 2 * sopf[n] for n in range(1, len(DATA) + 1)] == DATA
hits, zeros, region4, region2 = [], [], [], []
for k in range(1, N + 1):
    a = sigma[k] - 2 * sopf[k]
    if a == 0:
        zeros.append(k)
    elif sigma[k] % abs(a) == 0:
        hits.append(k)
    if sigma[k] <= 4 * sopf[k]:
        region4.append(k)
    if sigma[k] < 2 * sopf[k]:
        region2.append(k)
print(f"N = {N}: k with a(k) | sigma(k): {hits}")
print(f"k with a(k) = 0: {zeros}")
def family(k):
    return isprime(k) or k in (4, 35) or (k % 2 == 0 and isprime(k // 2)) or (k % 3 == 0 and isprime(k // 3))
print(f"k with sigma(k) <= 4*sopf(k): {len(region4)}; outside {{prime, 4, 2q, 3q, 35}}: "
      f"{[k for k in region4 if not family(k)]}")
print(f"k with sigma(k) < 2*sopf(k): all prime? {all(isprime(k) for k in region2)} (count {len(region2)})")
print(f"time {time.time() - t0:.1f} s")
