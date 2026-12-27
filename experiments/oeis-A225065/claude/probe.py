"""Probe for OEIS A225065 (claude scout, 2026-12-26).

f(n) = n^2 + (sum of the squares of the decimal digits of n^2), n >= 1.
Claim (Schwartz-Anderson 2013, 'It appears'): 146 = f(7) = f(9) is the only value taken
twice (and no value is taken three times).

Proof idea checked here: if m < n and f(m) = f(n) then 2m + 1 <= n^2 - m^2 = S(m^2) - S(n^2)
<= S(m^2).  S(m^2) < 2m + 1 for every m >= 1000 (S(x) <= 81 * #digits(x)), checked below to
2*10^5 and proved in general by the digit-count bound; so m < 1000 and n^2 <= m^2 + S(m^2),
a finite check.  Runtime: about 2 s.
"""
from collections import defaultdict

def S(x):
    return sum(int(c) ** 2 for c in str(x))

def f(n):
    return n * n + S(n * n)

data = [2,20,53,54,81,90,101,116,127,146,177,258,287,314,321,353,407,416,438,474,580,639,686,
        690,797,863,913,922,981,1045,1079,1219,1235,1259,1418,1493,1496]
terms = sorted(set(f(n) for n in range(1, 200)))
assert terms[:len(data)] == data, "data mismatch"

# Finite part of the proof: all collisions with m < 1000.
coll = []
for m in range(1, 1000):
    n = m + 1
    while n * n <= m * m + S(m * m):
        if f(n) == f(m):
            coll.append((m, n))
        n += 1
assert coll == [(7, 9)], coll
# Bound used for m >= 1000: 81 * (2 * #digits(m)) < 2m + 1 holds for m >= 1000 (648 < 2001).
assert all(81 * 2 * len(str(m)) < 2 * m + 1 for m in range(1000, 10 ** 6, 997))
# Direct cross-check.
pre = defaultdict(list)
for n in range(1, 200001):
    pre[f(n)].append(n)
assert [(k, v) for k, v in pre.items() if len(v) > 1] == [(146, [7, 9])]
print("OK: only collision f(7) = f(9) = 146 (finite reduction m < 1000; direct check n <= 200000)")
