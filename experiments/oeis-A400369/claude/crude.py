"""Round 2: check the crude, proof-shaped conditions (C1)-(C3) of the large-n argument.

n vertices, j = n - 2.  d* = least d with (d+1)(d+2) >= 2j.  Family B covers r <= C(j-d*+1,2) - 1.
Family S: e0 = ceil((n-1)/2), i = d* + 6, for e in [e0, e0 + i]:
  s(e) = max(0, 2e+1-n), K(e) = e // 2,
  (C0) s(e) <= K(e)
  (C1) C(K(e+1)+1, 2) >= n - 3 + C(s(e), 2)      (consecutive intervals overlap; e < e0+i)
  (C2) C(K(e0)+1, 2) >= (n-2)/2                   (start interval contains C(n-1,2))
  (C3) (n-2)(e0+i) - C(s(e0+i),2) >= C(n-1,2) + C(j,2) - C(j-d*+1,2)   (S reaches B's range)
Usage: python crude.py LO HI   (default 97 200000).  Prints the n where some condition fails.
"""
import sys
from math import comb

LO = int(sys.argv[1]) if len(sys.argv) > 1 else 97
HI = int(sys.argv[2]) if len(sys.argv) > 2 else 200000

fails = []
for n in range(LO, HI + 1):
    j = n - 2
    d = 0
    while (d + 1) * (d + 2) < 2 * j:
        d += 1
    e0 = n // 2  # = ceil((n-1)/2)
    i = d + 6
    ok = True
    s = lambda e: max(0, 2 * e + 1 - n)
    for e in range(e0, e0 + i + 1):
        if s(e) > e // 2:
            ok = False
        if e < e0 + i and comb((e + 1) // 2 + 1, 2) < n - 3 + comb(s(e), 2):
            ok = False
    if 2 * comb(e0 // 2 + 1, 2) < n - 2:
        ok = False
    if (n - 2) * (e0 + i) - comb(s(e0 + i), 2) < comb(n - 1, 2) + comb(j, 2) - comb(j - d + 1, 2):
        ok = False
    if not ok:
        fails.append(n)
print("crude conditions checked for n =", LO, "..", HI, "; failures:",
      fails if len(fails) < 60 else (fails[:30], "...", fails[-30:]))
