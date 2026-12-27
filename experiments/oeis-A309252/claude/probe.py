"""Probe for OEIS A309252 (claude scout, 2026-12-26).

a(1) = 1, a(2) = 2; a(n) = least m not in {a(1..n-1)} with |m - a(n-1)| not in {a(1..n-1)}.
Conjecture (Robert Israel, Dec 31 2025): a(n+1) = a(n) + 3 unless n = 1 or n = 7*2^k - 3.

Brute-force greedy straight from the definition (every candidate m from 1 up is tested),
then checks that a(n+1) = a(n) + 3 holds exactly when n is not in {1} u {7*2^k - 3}.
Also checks the structure used in the proof (claude notes): a(7*2^k - 2) = 7*2^k - 3 and
a(7*2^k - 3) = 2*(7*2^k - 3). Quadratic time: N = 6000 takes ~6 s, N = 50000 took 533 s.
"""
import sys
import time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
t = time.time()
used = bytearray(8 * N + 100)
a = [0, 1, 2]
used[1] = used[2] = 1
for n in range(3, N + 1):
    prev = a[-1]
    m = 1
    while used[m] or used[abs(m - prev)]:   # used[0] = 0, but m = prev is excluded by used[m]
        m += 1
    a.append(m)
    used[m] = 1
exc = {1} | {7 * 2**k - 3 for k in range(60)}
bad = [n for n in range(1, N) if (a[n + 1] != a[n] + 3) != (n in exc)]
k = 0
while 7 * 2**k - 2 <= N:
    s = 7 * 2**k - 3
    assert a[s + 1] == s and a[s] == 2 * s, k
    k += 1
print(f"N = {N}: n with the wrong behaviour: {bad[:20]} ({time.time() - t:.1f}s)")
