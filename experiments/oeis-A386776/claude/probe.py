"""A386776: a(n) = number of divisors d of n with d^d == d^n (mod n).
Question (Robert Israel, Mar 12 2026): is there a composite n with a(n) = 2?

Checks, for 2 <= n <= N:
  1. a(n) == 2 exactly when n is prime;
  2. for composite n and every prime q | n, the divisor d = n/q satisfies d^d == d^n (mod n)
     (the proof idea: if q | d then n = q*d | d^2 | d^d and d^n; otherwise q | d^(d(q-1)) - 1
     by Fermat and d | d^d, so n = q*d | d^d * (d^(n-d) - 1));
  3. the first 85 terms equal the data section.
Usage: python experiments/oeis-A386776/claude/probe.py [N]    (default 100000)
Result (2026-12-25): N = 100000, all checks pass, about 4 s.
"""
import sys
import time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
DATA = [1, 2, 2, 3, 2, 4, 2, 3, 3, 4, 2, 5, 2, 4, 4, 4, 2, 5, 2, 5, 4, 4, 2, 6, 3, 4, 4, 4, 2, 6, 2,
        5, 4, 4, 4, 6, 2, 4, 4, 6, 2, 6, 2, 4, 4, 4, 2, 8, 3, 5, 4, 5, 2, 7, 4, 5, 4, 4, 2, 8, 2, 4,
        5, 6, 4, 5, 2, 5, 4, 5, 2, 9, 2, 4, 5, 4, 4, 7, 2, 8, 4, 4, 2, 8, 4, 4]
t0 = time.time()
divs = [[] for _ in range(N + 1)]
for d in range(1, N + 1):
    for m in range(d, N + 1, d):
        divs[m].append(d)


def a(n):
    return sum(1 for d in divs[n] if pow(d, d, n) == pow(d, n, n))


assert [a(n) for n in range(1, len(DATA) + 1)] == DATA, "data mismatch"
for n in range(2, N + 1):
    prime = len(divs[n]) == 2
    assert (a(n) == 2) == prime, n
    if not prime:
        for q in divs[n]:
            if len(divs[q]) == 2:
                d = n // q
                assert 1 < d < n and pow(d, d, n) == pow(d, n, n), (n, q)
print(f"all checks pass for n <= {N} ({time.time() - t0:.1f} s)")
