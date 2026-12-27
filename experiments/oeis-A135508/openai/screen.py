"""Scan OEIS A135508. Pass --table to reproduce OpenaiWitness.lean's list."""

import argparse
from array import array
from math import isqrt, lcm
from time import perf_counter


def sieve(limit):
    spf = array("I", range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for j in range(p * p, limit + 1, p):
                if spf[j] == j:
                    spf[j] = p
    return spf


def scan(limit, spf):
    # Track exponents of x(n-1). The quotient c = n/gcd(n,x(n-1))
    # uses only the missing exponents of n. The multiplier is 2+c.
    val = array("I", [0]) * len(spf)
    first = array("I", [0]) * len(spf)
    eligible = bad = composite = 0
    direct = 1
    for n in range(2, limit + 1):
        m, c = n, 1
        while m > 1:
            q = spf[m]
            covered = val[q]
            while m % q == 0:
                m //= q
                if covered:
                    covered -= 1
                else:
                    c *= q
        if n <= 2000:
            nxt = 2 * direct + lcm(direct, n)
            assert nxt == (2 + c) * direct
            direct = nxt
        if spf[n] == n and (n < 4 or spf[n - 2] != n - 2):
            eligible += 1
            if c != n:
                bad += 1
                if bad <= 10:
                    print("exception:", n, c)
        if c > 1 and spf[c] != c:
            composite += 1
        m = c + 2
        while m > 1:
            q = spf[m]
            if not val[q]:
                first[q] = n
            val[q] += 1
            m //= q
    print("limit, eligible, failures, composite quotients:", limit, eligible, bad, composite)
    small = [q for q in range(3, isqrt(limit) + 1) if spf[q] == q]
    print("odd primes with no entry before q^2:", [q for q in small if not 0 < first[q] < q*q])
    print("latest relative entries (index/q^2, q, index):",
          sorted(((first[q]/(q*q), q, first[q]) for q in small), reverse=True)[:5])


def witnesses(limit, spf, show_table=False):
    # Look for r = kq - 2 prime, r >= 11, r = 2 mod 3.
    # q <= sqrt(limit) ensures every candidate with k <= q is in the sieve.
    missing = []
    records = []
    multipliers = [0] * ((isqrt(limit) + 1) // 2)
    for q in range(5, isqrt(limit) + 1):
        if spf[q] != q:
            continue
        for k in range(1, q + 1, 2):
            r = k*q - 2
            if r >= 11 and r % 3 == 2 and spf[r] == r:
                multipliers[q // 2] = k
                if not records or k > records[-1][0]:
                    records.append((k, q, r))
                break
        else:
            missing.append(q)
    print("no mod-3 witness for primes 5..%d:" % isqrt(limit), missing)
    print("record first k, q, r:", records)
    if show_table:
        print(multipliers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", action="store_true")
    args = parser.parse_args()
    start = perf_counter()
    limit = 1_000_000
    spf = sieve(limit + 2)
    scan(limit, spf)
    witnesses(limit, spf, args.table)
    print("seconds:", round(perf_counter() - start, 3))
