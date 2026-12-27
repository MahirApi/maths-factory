"""Erdos 835 probe (claude, screen session 2026-12-25). Standard library only.

A proper (k+1)-colouring of J(2k,k) (= the upstream `Property k`) makes every colour class an
S(k-1,k,2k) Steiner system: the k+1 sets T+{x} (x not in T) through a (k-1)-set T pairwise
meet in T, so they lie in a common (k+1)-set and get distinct colours, hence each colour exactly once.

(a) The standard integrality conditions for S(k-1,k,2k): for i = 0..k-1 the number
    C(2k-i, k-1-i) / (k-i) of blocks through an i-set must be an integer. Check for which k
    they all hold. The prediction is: exactly when k+1 is prime. This would be the composite case
    of the dichotomy reported on the forum (Ma-Tang).
(b) k = 4 sanity check: list all S(3,4,8) on 8 labelled points and find the largest family of
    pairwise disjoint ones. A 5-colouring of J(8,4) would need 5 of them.

Run: python experiments/erdos-835/claude/probe.py
"""
from math import comb
from itertools import combinations
import time


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def steiner_admissible(k):
    """Direct big-integer check of the integrality conditions."""
    return all(comb(2 * k - i, k - 1 - i) % (k - i) == 0 for i in range(k))


def vfact(n, q):
    """Exponent of the prime q in n! (Legendre)."""
    v = 0
    while n:
        n //= q
        v += n
    return v


def steiner_admissible_fast(k):
    """Same conditions via C(2k-i,k-1-i)/(k-i) = C(k+j,k)/(k+1) with j = k-i in 1..k,
    checked with Legendre's formula for each prime power dividing k+1."""
    m, fac, q = k + 1, {}, 2
    while q * q <= m:
        while m % q == 0:
            fac[q] = fac.get(q, 0) + 1
            m //= q
        q += 1
    if m > 1:
        fac[m] = fac.get(m, 0) + 1
    return all(vfact(k + j, q) - vfact(k, q) - vfact(j, q) >= e
               for q, e in fac.items() for j in range(1, k + 1))


def part_a(K=3000, K_direct=250):
    agree = all(steiner_admissible(k) == steiner_admissible_fast(k) for k in range(3, K_direct + 1))
    bad = [k for k in range(3, K + 1) if steiner_admissible_fast(k) != is_prime(k + 1)]
    surv = [k for k in range(3, 201) if steiner_admissible_fast(k)]
    print(f"(a) direct and Legendre checks agree for k in [3,{K_direct}]: {agree}")
    print(f"    k in [3,{K}]: S(k-1,k,2k) integrality holds iff k+1 prime: {not bad}"
          + (f"  mismatches: {bad[:20]}" if bad else ""))
    print(f"    surviving k <= 200: {surv}")


def all_sqs8():
    pts = range(8)
    quads = [frozenset(q) for q in combinations(pts, 4)]
    triples = [frozenset(t) for t in combinations(pts, 3)]
    by_triple = {t: [q for q in quads if t <= q] for t in triples}
    out = []

    def rec(covered, chosen):
        if len(covered) == len(triples):
            out.append(frozenset(chosen))
            return
        t = next(t for t in triples if t not in covered)  # lexicographically first uncovered
        for q in by_triple[t]:
            ts = [frozenset(x) for x in combinations(sorted(q), 3)]
            if any(x in covered for x in ts):
                continue
            covered.update(ts)
            chosen.append(q)
            rec(covered, chosen)
            chosen.pop()
            covered.difference_update(ts)

    rec(set(), [])
    return out


def max_disjoint(systems):
    n = len(systems)
    adj = [{j for j in range(n) if j != i and not (systems[i] & systems[j])} for i in range(n)]
    best = []

    def clique(cur, cand):
        nonlocal best
        if len(cur) > len(best):
            best = cur[:]
        for v in sorted(cand):
            if len(cur) + len(cand) <= len(best):
                return
            clique(cur + [v], cand & adj[v])
            cand = cand - {v}

    clique([], set(range(n)))
    return best


def part_b():
    systems = all_sqs8()
    comp_closed = all(all(frozenset(range(8)) - q in s for q in s) for s in systems)
    best = max_disjoint(systems)
    print(f"(b) labelled S(3,4,8): {len(systems)} systems, each with "
          f"{len(next(iter(systems)))} blocks; all complement-closed: {comp_closed}")
    print(f"    largest family of pairwise disjoint S(3,4,8): {len(best)} (a 5-colouring of "
          f"J(8,4) needs 5) -> Property 4 fails: {len(best) < 5}")


if __name__ == "__main__":
    t0 = time.time()
    part_a()
    part_b()
    print(f"runtime {time.time() - t0:.1f}s")
