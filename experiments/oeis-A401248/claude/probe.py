"""Probe for OEIS A401248 (Omar E. Pol's Conjectures 1 and 2).

2-dense sublists of divisors of n: split the sorted divisors 1 = d_1 < ... < d_t = n wherever
d_{r+1} > 2*d_r (definition in A384222). A401248(n) is the minimum length of such a sublist.
Conjecture 1: the minimum equals the length of the first sublist. Conjecture 2: it equals the
length of the last sublist.

This script checks, for n <= N:
  (a) both conjectures directly;
  (b) the lemma behind the informal proof in problems/oeis-A401248/notes/claude.md: if c is
      the smallest element of a sublist C other than the first sublist F, then c*d divides n
      for every d in F, and c*F is contained in C. (So |C| >= |F|.)
It also checks (c) the more general statement with ratio bound K in place of 2 for odd m and
K = 2^(e+1), which by the A384222 proof of Conjecture 2 covers n = 2^e * m for every e <= E.

Usage: python experiments/oeis-A401248/claude/probe.py [N] [M] [E]
Defaults N = 10^6, M = 10^5, E = 40 (about 20 s). Recorded runs:
  N = 10^7 direct (a): no counterexample (about 3 min, earlier script version);
  M = 10^6, E = 40 for (c): no counterexample (46 s);
  lemma (b) with general K: no failure for odd m <= 2*10^5, e <= 30.
"""

import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
M = int(sys.argv[2]) if len(sys.argv) > 2 else 10**5
E = int(sys.argv[3]) if len(sys.argv) > 3 else 40
L = max(N, M)

spf = list(range(L + 1))
i = 2
while i * i <= L:
    if spf[i] == i:
        for j in range(i * i, L + 1, i):
            if spf[j] == j:
                spf[j] = i
    i += 1


def divisors(n):
    ds = [1]
    while n > 1:
        p = spf[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        ds = [d * p**k for d in ds for k in range(e + 1)]
    return sorted(ds)


def runs(ds, K):
    out = [[ds[0]]]
    for a, b in zip(ds, ds[1:]):
        if b <= K * a:
            out[-1].append(b)
        else:
            out.append([b])
    return out


def check(n, ds, K):
    R = runs(ds, K)
    sizes = [len(r) for r in R]
    conj = min(sizes) == sizes[0] == sizes[-1]
    F = R[0]
    lemma = True
    for C in R[1:]:
        c = C[0]
        Cs = set(C)
        if any(n % (c * d) or (c * d) not in Cs for d in F):
            lemma = False
    return conj, lemma


bad_conj = bad_lemma = 0
for n in range(1, N + 1):
    conj, lemma = check(n, divisors(n), 2)
    if not conj:
        bad_conj += 1
        if bad_conj <= 5:
            print("CONJECTURE FAILS at n =", n, [len(r) for r in runs(divisors(n), 2)])
    if not lemma:
        bad_lemma += 1
        if bad_lemma <= 5:
            print("lemma fails at n =", n)
print(f"(a),(b) direct, n <= {N}: conjecture failures {bad_conj}, lemma failures {bad_lemma}")

bad = 0
for m in range(1, M + 1, 2):
    ds = divisors(m)
    for e in range(E + 1):
        conj, lemma = check(m, ds, 2 ** (e + 1))
        if not (conj and lemma):
            bad += 1
            if bad <= 5:
                print("general-K failure at m =", m, "e =", e)
print(f"(c) odd m <= {M}, K = 2^(e+1), e <= {E}: failures {bad}")
