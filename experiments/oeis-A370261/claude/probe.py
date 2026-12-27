"""Probe for OEIS A370261 (claude, 2026-12-25).

A370261: a(n) = sqrt(A370259(2n)/(n+1)) = sqrt((T(2n, 2n+1) - 1)/((n+1)*(2n)^3)), n >= 1,
T = Chebyshev polynomial of the first kind. "The sequence is conjectured to be integral."
(Equivalently, A370259's comment "a(2n) = (n+1) * a square".)

Proof lead checked here: T(2n,x) - 1 = 2*(x^2-1)*U(n-1,x)^2, so with x = 2n+1,
(T - 1)/((n+1)(2n)^3) = (U(n-1,2n+1)/n)^2, and n | U(n-1,2n+1) because
U(n-1,x) == U(n-1,1) = n (mod x-1 = 2n).

Run: python experiments/oeis-A370261/claude/probe.py [N]   (N = 400: about 2 s)
"""
import sys
from math import isqrt

N = int(sys.argv[1]) if len(sys.argv) > 1 else 400

def T(m, x):
    a, b = 1, x
    for _ in range(m):
        a, b = b, 2 * x * b - a
    return a

def U(m, x):  # U(-1) = 0, U(0) = 1
    a, b = 0, 1
    for _ in range(m):
        a, b = b, 2 * x * b - a
    return b

DATA = [1, 5, 65, 1449, 46561, 1968525, 103565057, 6531391313, 480749649601,
        40482981221781, 3840053099665729, 405275779792031225, 47113209228513626017,
        5982545638922153790749, 823992221632687352744961, 122360935410018418223907489,
        19489013519781051891806113153]
vals, bad = [], []
for n in range(1, N + 1):
    x = 2 * n + 1
    num = T(2 * n, x) - 1
    den = (n + 1) * (2 * n) ** 3
    q, r = divmod(num, den)
    s = isqrt(q) if r == 0 else -1
    ok = r == 0 and s * s == q
    u = U(n - 1, x)
    ok = ok and u % n == 0 and u // n == s
    ok = ok and T(2 * n, x) - 1 == 2 * (x * x - 1) * u * u
    if not ok:
        bad.append(n)
    vals.append(s)
print("matches the OEIS data:", vals[:len(DATA)] == DATA)
print(f"n <= {N}: failures of integrality / square / U-formula: {bad[:10]} (count {len(bad)})")
print("U(n-1,2n+1)/n is odd for all n checked:", all((U(n - 1, 2 * n + 1) // n) % 2 == 1 for n in range(1, N + 1)))
