"""Probe OEIS A378277 (claude-opus-5-5, scout): 'Conjecture: Alt. row sums of the harmonic
triangle are Fibonacci(n-2) / Fibonacci(n+1), where Fibonacci(-1) = 1.'
Harmonic triangle entries are 1/T(n,k), T(n,k) = F(k)F(k+2) for 1 <= k < n, T(n,n) = F(n)F(n+1).
The entry does not say which sign convention 'alt.' means, so test the usual ones.
Run: python experiments/oeis-A378277/claude/probe.py [N]
"""
import sys
from fractions import Fraction as Q

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
F = {-1: 1, 0: 0, 1: 1}
for i in range(2, N + 5):
    F[i] = F[i - 1] + F[i - 2]
T = lambda n, k: F[k] * F[k + 2] if k < n else F[n] * F[n + 1]
data = [1,2,2,2,3,6,2,3,10,15,2,3,10,24,40]
assert [T(n, k) for n in range(1, 6) for k in range(1, n + 1)] == data
conv = {
    "(-1)^(k+1)": lambda n, k: (-1) ** (k + 1),
    "(-1)^(k)": lambda n, k: (-1) ** k,
    "(-1)^(n-k)": lambda n, k: (-1) ** (n - k),
}
for name, s in conv.items():
    ok = [n for n in range(1, N + 1)
          if sum(Q(s(n, k), T(n, k)) for k in range(1, n + 1)) == Q(F[n - 2], F[n + 1])]
    print(f"sign {name}: holds for {len(ok)} of n = 1..{N}; first failures:",
          [n for n in range(1, 12) if n not in ok])
print("row sums all 1:", all(sum(Q(1, T(n, k)) for k in range(1, n + 1)) == 1 for n in range(1, N + 1)))
