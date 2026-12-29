"""Quick probe for OEIS A358016 (scout, claude-opus-5-5, 2026-12-29).

A358016: for n >= 3, a(n) = largest k <= n-2 with k^2 == 1 (mod n).
Comment on the entry: "It appears that the terms > 1 comprise the sequence A277777."
A277777(m) = largest nontrivial square root of unity mod A033949(m), where A033949 lists the
positive integers that do not have a primitive root.

Checks:
 1. a(n) by brute force matches the OEIS data (n = 3..78).
 2. For 3 <= n <= N_BRUTE: a(n) > 1  <=>  (Z/n)^* is not cyclic, where cyclicity is decided
    by brute force (does some unit have multiplicative order phi(n)?), independent of theory.
 3. For 3 <= n <= N: a(n) > 1  <=>  n is not 4, p^k or 2 p^k (p odd prime), i.e. the
    classical characterization of the n with a primitive root (Mathlib: ZMod.isCyclic_units_iff).
 4. The subsequence of terms > 1 starts with the 66 terms of A277777 shown on the OEIS page.
 5. The explicit witnesses of the planned proof: if 4 | n and n >= 8 then n/2 + 1 is a
    nontrivial root; otherwise n = A*B with gcd(A,B) = 1, A, B >= 3, and the CRT root
    x == 1 (mod A), x == -1 (mod B) is nontrivial.

Standard library only. Run: python experiments/oeis-A358016/claude/probe.py
"""
import math
import sys
import time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
N_BRUTE = int(sys.argv[2]) if len(sys.argv) > 2 else 3000

OEIS_DATA = [1, 1, 1, 1, 1, 5, 1, 1, 1, 7, 1, 1, 11, 9, 1, 1, 1, 11, 13, 1, 1, 19, 1, 1, 1, 15,
             1, 19, 1, 17, 23, 1, 29, 19, 1, 1, 25, 31, 1, 29, 1, 23, 26, 1, 1, 41, 1, 1, 35, 27,
             1, 1, 34, 43, 37, 1, 1, 49, 1, 1, 55, 33, 51, 43, 1, 35, 47, 41, 1, 55, 1, 1, 49,
             39, 43, 53]  # n = 3, 4, ...
A277777_DATA = [5, 7, 11, 9, 11, 13, 19, 15, 19, 17, 23, 29, 19, 25, 31, 29, 23, 26, 41, 35, 27,
                34, 43, 37, 49, 55, 33, 51, 43, 35, 47, 41, 55, 49, 39, 43, 53, 71, 71, 69, 59, 67,
                71, 64, 47, 61, 56, 79, 89, 51, 67, 79, 76, 55, 89, 73, 97, 77, 91, 59, 64, 69,
                109, 83, 63, 71]


def a(n):
    # roots come in pairs k <-> n-k, so the largest root <= n-2 is n - (smallest root >= 2)
    for k in range(2, n - 1):
        if k * k % n == 1:
            return n - k
    return 1


def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def phi(n):
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r


def cyclic_brute(n):
    ph = phi(n)
    qs = list(factor(ph))
    for g in range(1, n):
        if math.gcd(g, n) != 1:
            continue
        if all(pow(g, ph // q, n) != 1 for q in qs):
            return True
    return ph == 1


def has_prim_root_char(n):
    if n in (1, 2, 4):
        return True
    m = n // 2 if n % 2 == 0 else n
    if n % 4 == 0:
        return False
    f = factor(m)
    return len(f) == 1 and 2 not in f


def witness(n):
    if n % 4 == 0 and n >= 8:
        return n // 2 + 1
    # split n = A*B, coprime, A, B >= 3
    f = factor(n)
    items = sorted(f.items())
    for mask in range(1, 2 ** len(items) - 1):
        A = 1
        for i, (p, e) in enumerate(items):
            if mask >> i & 1:
                A *= p ** e
        B = n // A
        if A >= 3 and B >= 3:
            # x == 1 mod A, x == -1 mod B
            x = (1 * B * pow(B, -1, A) + (-1) * A * pow(A, -1, B)) % n
            return x
    return None


def main():
    t0 = time.time()
    vals = {n: a(n) for n in range(3, N + 1)}
    ok1 = [vals[n] for n in range(3, 3 + len(OEIS_DATA))] == OEIS_DATA
    print("1. OEIS data n=3..%d matches:" % (2 + len(OEIS_DATA)), ok1)

    bad2 = [n for n in range(3, N_BRUTE + 1) if (vals[n] > 1) == cyclic_brute(n)]
    print("2. a(n)>1 <=> (Z/n)^* not cyclic (brute), 3<=n<=%d; failures:" % N_BRUTE, bad2[:10])

    bad3 = [n for n in range(3, N + 1) if (vals[n] > 1) == has_prim_root_char(n)]
    print("3. a(n)>1 <=> no primitive root (characterization), 3<=n<=%d; failures:" % N, bad3[:10])

    big = [vals[n] for n in range(3, N + 1) if vals[n] > 1]
    ok4 = big[:len(A277777_DATA)] == A277777_DATA
    print("4. terms > 1 start with the 66 shown terms of A277777:", ok4,
          "(%d terms > 1 for n <= %d)" % (len(big), N))

    bad5 = []
    for n in range(3, N + 1):
        if not has_prim_root_char(n):
            x = witness(n)
            if x is None or x * x % n != 1 or x % n in (1, n - 1):
                bad5.append(n)
    print("5. explicit nontrivial roots for every n without primitive root, n<=%d; failures:" % N,
          bad5[:10])
    print("runtime %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
