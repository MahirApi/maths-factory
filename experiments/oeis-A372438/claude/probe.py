"""Probe for OEIS A372438: numbers whose least binary index (1 + 2-adic valuation)
equals their greatest prime index (pi of the largest prime factor).
Question: "Are there any squarefree terms > 6?"

Lists all terms up to NMAX, compares with the data and lists the squarefree ones.
Runtime: about 1 s.
"""
NMAX = 10**6
OEIS = [6, 18, 20, 54, 56, 60, 100, 162, 168, 176, 180, 280, 300, 392, 416, 486, 500, 504,
        528, 540, 840, 880, 900, 1088, 1176, 1232, 1248, 1400, 1458, 1500, 1512, 1584, 1620,
        1936, 1960, 2080, 2432, 2500, 2520, 2640, 2700, 2744, 2912, 3264, 3528, 3696, 3744, 4200]

gpf = [0] * (NMAX + 1)
for p in range(2, NMAX + 1):
    if gpf[p] == 0:
        for m in range(p, NMAX + 1, p):
            gpf[m] = p
pi = [0] * (NMAX + 1)
c = 0
for m in range(NMAX + 1):
    if m >= 2 and gpf[m] == m:
        c += 1
    pi[m] = c
sqfree = [True] * (NMAX + 1)
for p in range(2, int(NMAX ** 0.5) + 1):
    for m in range(p * p, NMAX + 1, p * p):
        sqfree[m] = False
terms = []
for n in range(2, NMAX + 1):
    v = (n & -n).bit_length()          # least binary index
    if v == pi[gpf[n]]:
        terms.append(n)
assert terms[:len(OEIS)] == OEIS
print("terms <= %d: %d; squarefree terms:" % (NMAX, len(terms)), [t for t in terms if sqfree[t]])
