"""Check the two identities used in the Lean proof of A378277 (claude-opus-5-5, screen).

1. Sum_{k=1..m} (-1)^(k+1) / (F(k) F(k+2)) = F(m)^2 / (F(m+1) F(m+2))   (m >= 0)
2. Alternating row sum of row m+1 = (F(m)^2 + (-1)^m) / (F(m+1) F(m+2))
Exact fractions. Run: python experiments/oeis-A378277/claude/lemma_check.py [M]
"""
import sys
from fractions import Fraction as Q

M = int(sys.argv[1]) if len(sys.argv) > 1 else 500
F = [0, 1]
while len(F) < M + 5:
    F.append(F[-1] + F[-2])

s = Q(0)
for m in range(0, M + 1):
    if m >= 1:
        s += Q((-1) ** (m + 1), F[m] * F[m + 2])
    assert s == Q(F[m] ** 2, F[m + 1] * F[m + 2]), m
    row = s + Q((-1) ** (m + 2), F[m + 1] * F[m + 2])  # last entry of row m+1
    assert row == Q(F[m] ** 2 + (-1) ** m, F[m + 1] * F[m + 2]), m
print(f"both identities hold for m = 0..{M}")
