"""Search for counterexamples to the key lemma behind UPD1 of MathOverflow 516491.

Setting (see notes/claude.md, round 1). S is a finite set of odd primes, q is even, and
A = {m in [1, 2q] : some p in S divides m}. "q works for S" means: for every j in [1, q],
j in A  <=>  j + q in A.
Lemma: if q works for S, every p in S with p <= 2q divides q.

Reduction: enlarging S by odd primes that divide q keeps "q works", so a counterexample exists
for q iff there is a NONEMPTY set B of odd primes p <= 2q with p not dividing q such that, on the
pairs (j, j+q) with j in [1, q] and gcd(j, q) having no odd prime... precisely: with
gcd(j, odd part of q) = 1, "j has a prime in B" <=> "j+q has a prime in B".

The script runs unit propagation (a side with no live candidate primes forces every candidate of
the other side out of B), then an exhaustive backtracking search on what survives.

Usage: python experiments/mo-516491/claude/lemma_search.py [Q]   (all even q <= Q; default 2000)
"""
import sys
import time

Q = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
t0 = time.time()

LIM = 2 * Q + 2
spf = list(range(LIM + 1))
for i in range(2, int(LIM ** 0.5) + 1):
    if spf[i] == i:
        for k in range(i * i, LIM + 1, i):
            if spf[k] == k:
                spf[k] = i


def primes_of(m):
    out = []
    while m > 1:
        p = spf[m]
        out.append(p)
        while m % p == 0:
            m //= p
    return out


def check_q(q):
    """Return (residual_after_propagation, nonempty_B_or_None)."""
    qodd = set(p for p in primes_of(q) if p != 2)
    pairs = []
    for j in range(1, q + 1):
        pj = primes_of(j)
        if any(p in qodd for p in pj):
            continue
        L = frozenset(p for p in pj if p != 2)
        R = frozenset(p for p in primes_of(j + q) if p != 2)
        pairs.append((L, R))
    cand = set()
    for L, R in pairs:
        cand |= L
        cand |= R
    # propagation
    changed = True
    while changed:
        changed = False
        for L, R in pairs:
            l = L & cand
            r = R & cand
            if not l and r:
                cand -= r
                changed = True
            elif not r and l:
                cand -= l
                changed = True
    if not cand:
        return 0, None
    residual = len(cand)
    live = [(L & cand, R & cand) for L, R in pairs]
    live = [(l, r) for l, r in live if l or r]
    cl = sorted(cand)

    # backtracking: assign each candidate in/out, check constraints when fully decided
    def ok(assign, final):
        for l, r in live:
            li = [assign.get(p) for p in l]
            ri = [assign.get(p) for p in r]
            lt = True in li
            rt = True in ri
            lu = None in li
            ru = None in ri
            lf = not lt and not lu
            rf = not rt and not ru
            if (lt and rf) or (rt and lf):
                return False
        return True

    def rec(i, assign):
        if i == len(cl):
            if any(assign.values()):
                return {p for p, v in assign.items() if v}
            return None
        for v in (True, False):
            assign[cl[i]] = v
            if ok(assign, False):
                res = rec(i + 1, assign)
                if res:
                    return res
            del assign[cl[i]]
        return None

    if residual > 22:
        return residual, "TOO_BIG"
    return residual, rec(0, {})


worst = 0
found = []
for q in range(2, Q + 1, 2):
    residual, B = check_q(q)
    worst = max(worst, residual)
    if B:
        found.append((q, B))
        print("COUNTEREXAMPLE q =", q, "B =", B if B == "TOO_BIG" else sorted(B))
print("even q <= %d checked; max residual after propagation = %d" % (Q, worst))
print("counterexamples:", len(found))
print("time %.1f s" % (time.time() - t0))
