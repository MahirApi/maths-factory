"""Probe for OEIS A394431: the smallest base b, 1 < b < n, in which the digit sum of n is
largest (a(1) = a(2) = 1).  Conjecture (Sean A. Irvine, 2026): a(n) = ceiling((n+1)/2) for n > 8.

Checks:
  * brute force a(n) for n <= N reproduces the 71 OEIS data terms and the conjecture for 9 <= n <= N;
  * the two inequalities used by the informal proof, for 9 <= n <= M:
      s_b(n) <= (n mod b) + (n div b)                    for all 2 <= b < n,
      bound(b, n) < ceiling(n/2) for all 2 <= b <= n div 2, where bound = 2 + n div 4 for b = 2
      and (n mod b) + (n div b) for b >= 3 (this is what the proof shows for n >= 13).
Run: python experiments/oeis-A394431/claude/probe.py [N] [M]   (defaults 3000, 6000; about 10 s)
"""
import sys, time
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
M = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
DATA = [1, 1, 2, 3, 3, 4, 4, 3, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14,
        15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20, 20, 21, 21, 22, 22, 23, 23, 24, 24, 25, 25, 26,
        26, 27, 27, 28, 28, 29, 29, 30, 30, 31, 31, 32, 32, 33, 33, 34, 34, 35, 35, 36, 36]
def s(n, b):
    t = 0
    while n:
        t += n % b; n //= b
    return t
def a(n):
    if n <= 2: return 1
    best, arg = -1, None
    for b in range(2, n):
        v = s(n, b)
        if v > best: best, arg = v, b
    return arg
t0 = time.time()
vals = [a(n) for n in range(1, N + 1)]
assert vals[:len(DATA)] == DATA, "data mismatch"
bad = [n for n in range(9, N + 1) if vals[n - 1] != -(-(n + 1) // 2)]
print(f"brute force n <= {N}: data match; exceptions to a(n) = ceil((n+1)/2), n > 8: {bad}  ({time.time()-t0:.1f} s)")
t0 = time.time()
fail1 = fail2 = []
for n in range(9, M + 1):
    c = -(-n // 2)
    for b in range(2, n):
        if s(n, b) > n % b + n // b:
            fail1 = fail1 + [(n, b)]
    for b in range(2, n // 2 + 1):
        bound = 2 + n // 4 if b == 2 else n % b + n // b
        if bound >= c:
            fail2 = fail2 + [(n, b)]
print(f"9 <= n <= {M}: lemma failures {fail1[:5]}; bound >= ceil(n/2) cases {fail2[:20]}  ({time.time()-t0:.1f} s)")
