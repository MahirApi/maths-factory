"""Probe for OEIS A329885 (scout, claude-opus-5-5, 2026-12-26).

a(n) = A051903(n) mod A002322(n): maximal prime exponent of n, reduced mod Carmichael lambda(n).
Comment (Antti Karttunen, Dec 2019): "This differs from A051903 at n = 2, 4, 8, 12, 16, 24, 48,
80, 240. Are there any other such n? (None other found <= 201326592.)"

a(n) differs from A051903(n) exactly when A051903(n) >= lambda(n). The probe lists those n up
to N with a smallest-prime-factor sieve, and checks the first 105 terms against the data.
Run: python experiments/oeis-A329885/claude/probe.py [N]   (default N = 3*10^6, about 20 s)
"""
import math
import sys
import time

DATA = [0, 0, 1, 0, 1, 1, 1, 1, 2, 1, 1, 0, 1, 1, 1, 0, 1, 2, 1, 2, 1, 1, 1, 1, 2, 1, 3, 2, 1, 1,
        1, 5, 1, 1, 1, 2, 1, 1, 1, 3, 1, 1, 1, 2, 2, 1, 1, 0, 2, 2, 1, 2, 1, 3, 1, 3, 1, 1, 1, 2,
        1, 1, 2, 6, 1, 1, 1, 2, 1, 1, 1, 3, 1, 1, 2, 2, 1, 1, 1, 0, 4, 1, 1, 2, 1, 1, 1, 3, 1, 2,
        1, 2, 1, 1, 1, 5, 1, 2, 2, 2, 1, 1, 1, 3, 1]
KNOWN = [2, 4, 8, 12, 16, 24, 48, 80, 240]


def lam_pp(p: int, e: int) -> int:
    if p == 2:
        return 1 if e == 1 else 2 if e == 2 else 2 ** (e - 2)
    return p ** (e - 1) * (p - 1)


def main(N: int) -> None:
    t0 = time.time()
    spf = list(range(N + 1))
    for i in range(2, math.isqrt(N) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    hits, terms = [], []
    for n in range(1, N + 1):
        m, lam, emax = n, 1, 0
        while m > 1:
            p, e = spf[m], 0
            while m % p == 0:
                m //= p
                e += 1
            lam = lam * lam_pp(p, e) // math.gcd(lam, lam_pp(p, e))
            emax = max(emax, e)
        if n <= len(DATA):
            terms.append(emax % lam)
        if emax >= lam:
            hits.append(n)
    assert terms == DATA, "data mismatch"
    print(f"N = {N}: data a(1..{len(DATA)}) match; n with A051903(n) >= lambda(n): {hits}; "
          f"equal to the known list: {hits == KNOWN}; {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3 * 10**6)
