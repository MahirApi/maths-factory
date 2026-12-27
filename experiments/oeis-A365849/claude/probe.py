"""Probe for OEIS A365849 (scout, claude-opus-5-5, 2026-12-26).

A365849: triangular numbers that are the product of two distinct primes of the form 4k+3.
Claim (Hugo Pfoertner, Nov 2023, "Apparently"): a(n) == 1 (mod 36) for n >= 2.

Checks every triangular number T(m) = m(m+1)/2 with m <= M (T up to ~5*10^11 for M = 10^6):
  1. the terms found match the OEIS data;
  2. every term other than 21 is == 1 (mod 36);
  3. every term is p*(2p+1) with p == 3 (mod 4), and every term other than 21 has p == 11 (mod 12)
     (the structure used in the proof).
Factorisation by a smallest-prime-factor sieve up to M+1. Standard library only, about 10 s.
"""
import time

DATA = [21, 253, 1081, 13861, 34453, 64261, 73153, 114481, 126253, 258121, 351541, 371953,
        392941, 482653, 869221, 933661, 1034641, 1104841, 1660753, 2077741, 2126953, 2434321,
        2992681, 4142881, 4212253, 4495501, 4567753, 4862521]


def main(M=10**6):
    t0 = time.time()
    spf = list(range(M + 2))
    i = 2
    while i * i <= M + 1:
        if spf[i] == i:
            for j in range(i * i, M + 2, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1

    def factor(x):
        f = {}
        while x > 1:
            p = spf[x]
            f[p] = f.get(p, 0) + 1
            x //= p
        return f

    terms = []
    for m in range(1, M + 1):
        f = factor(m)
        for p, e in factor(m + 1).items():
            f[p] = f.get(p, 0) + e
        f[2] = f.get(2, 0) - 1  # divide by 2
        if f[2] == 0:
            del f[2]
        if len(f) == 2 and all(e == 1 for e in f.values()) and all(p % 4 == 3 for p in f):
            terms.append((m * (m + 1) // 2, sorted(f)))
    vals = [t for t, _ in terms]
    assert vals[:len(DATA)] == DATA, "data mismatch"
    for t, (p, q) in terms:
        assert q == 2 * p + 1 and p % 4 == 3, (t, p, q)
        if t != 21:
            assert t % 36 == 1 and p % 12 == 11, t
    print(f"A365849: {len(vals)} terms with T(m), m <= {M} (largest {vals[-1]}); all are p(2p+1) "
          f"with p == 3 mod 4, and all but 21 are == 1 mod 36 ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
