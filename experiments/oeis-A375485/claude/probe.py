"""Probe OEIS A375485: a(n) = #{0 <= j <= n : n XOR j is prime}.

Checks, by brute force for every n < 2^K (default K = 13, i.e. n <= 8191):
  1. the first OEIS terms;
  2. the conjecture: for 2^k <= n < 2^(k+1), a(n) + a(3*2^k - 1 - n) depends only on k;
  3. the closed form of that sum:  2*P(k) + Q(k), where
     P(k) = #primes in [2^k, 2^(k+1))  and  Q(k) = #primes in [0, 2^k);
  4. the two lemmas behind the proof:
     (L1) a(2^k + m) = P(k) + a(m)          for 0 <= m < 2^k,
     (L2) a(m) + a(2^k - 1 - m) = Q(k)       for 0 <= m < 2^k.
Usage: python experiments/oeis-A375485/claude/probe.py [K]
"""
import sys
import time

K = int(sys.argv[1]) if len(sys.argv) > 1 else 13
N = 1 << K
t0 = time.time()

# sieve up to 2N (XORs of numbers < N are < N, but keep room)
lim = 2 * N
isp = bytearray([1]) * lim
isp[0] = isp[1] = 0
for p in range(2, int(lim ** 0.5) + 1):
    if isp[p]:
        isp[p * p::p] = bytearray(len(range(p * p, lim, p)))

a = [sum(isp[n ^ j] for j in range(n + 1)) for n in range(N)]

OEIS = [0, 0, 2, 2, 2, 2, 4, 4, 2, 2, 4, 4, 4, 4, 6, 6, 5, 5, 7, 7, 7, 7, 9, 9, 7, 7, 9, 9, 9, 9, 11, 11,
        7, 7, 9, 9, 9, 9, 11, 11, 9, 9, 11, 11, 11, 11, 13, 13, 12, 12, 14, 14, 14, 14, 16, 16, 14, 14,
        16, 16, 16, 16, 18, 18, 13, 13, 15, 15, 15, 15, 17, 17, 15, 15, 17]
assert a[:len(OEIS)] == OEIS, "first terms differ from OEIS"


def count_primes(lo, hi):  # primes in [lo, hi)
    return sum(isp[lo:hi])


for k in range(K):
    B = 1 << k
    P, Q = count_primes(B, 2 * B), count_primes(0, B)
    sums = {a[n] + a[3 * B - 1 - n] for n in range(B, 2 * B)}
    assert sums == {2 * P + Q}, (k, sums, 2 * P + Q)
    assert all(a[B + m] == P + a[m] for m in range(B)), ("L1", k)
    assert all(a[m] + a[B - 1 - m] == Q for m in range(B)), ("L2", k)
    print(f"k={k:2d}  block [{B},{2*B})  sum = {2*P+Q:5d}  (P={P}, Q={Q})  conjecture, L1, L2 OK")

print(f"All checks passed for n < 2^{K} = {N}. Runtime {time.time() - t0:.1f} s")
