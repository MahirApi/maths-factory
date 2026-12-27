"""A385008: k such that some 0 < m < k has sigma(m)^2 + sigma(k)^2 = 2*(m+k)^2.

Question in the entry (David A. Corneth, Jun 29 2025): "Terms <= 2500000 are 2, 3 or 4
(mod 6). Are there any terms from a different residue class?"

The larger member k of an amicable pair (m, k) is a term (the entry says so), because
sigma(m) = sigma(k) = m + k. So an amicable pair whose larger member is 0, 1 or 5 (mod 6)
answers the question. This script:

1. verifies the amicable pair m = 5480828320492525, k = 5786392931193875 (both coprime to 6)
   by trial-division factorization and the multiplicative formula for sigma;
2. optionally scans a local copy of the OEIS b-file b002046.txt (larger members of amicable
   pairs, ordered by smaller member) for residues mod 6:
       python experiments/oeis-A385008/claude/probe.py path/to/b002046.txt
   (the claude scout downloaded https://oeis.org/A002046/b002046.txt on 2026-12-26: 415523
   pairs; residues 2: 117565, 3: 180060, 4: 117897, 5: 1, the single one being index 155673).
3. brute-forces the definition for small k as a sanity check of the reading (k <= 3000).

Standard library only; runs in about 2 s without the b-file.
"""
import sys


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
        if d > 10**6:
            break
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def sigma_from(f):
    s = 1
    for p, e in f.items():
        s *= (p ** (e + 1) - 1) // (p - 1)
    return s


def is_prime_small(p):
    return p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))


m, k = 5480828320492525, 5786392931193875
fm, fk = factor(m), factor(k)
assert all(is_prime_small(p) for p in list(fm) + list(fk))
sm, sk = sigma_from(fm), sigma_from(fk)
print("m =", m, "=", " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(fm.items())))
print("k =", k, "=", " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(fk.items())))
print("sigma(m) =", sm, " sigma(k) =", sk, " m + k =", m + k)
assert sm == sk == m + k and 0 < m < k
assert sm * sm + sk * sk == 2 * (m + k) ** 2
print("k mod 6 =", k % 6, " m mod 6 =", m % 6, "-> k is a term of A385008 with k == 5 (mod 6)")

if len(sys.argv) > 1:
    from collections import Counter
    vals = []
    for line in open(sys.argv[1]):
        line = line.strip()
        if line and not line.startswith("#"):
            i, v = line.split()[:2]
            vals.append((int(i), int(v)))
    print(len(vals), "pairs; residues mod 6:", dict(Counter(v % 6 for _, v in vals)))
    print("not 2, 3, 4 mod 6:", [(i, v) for i, v in vals if v % 6 not in (2, 3, 4)])

# sanity check of the definition on small k: reproduce the start of the data
N = 3000
sig = [0] * (N + 1)
for d in range(1, N + 1):
    for j in range(d, N + 1, d):
        sig[j] += d
terms = [kk for kk in range(2, N + 1)
         if any(sig[mm] ** 2 + sig[kk] ** 2 == 2 * (mm + kk) ** 2 for mm in range(1, kk))]
print("terms <= 3000:", terms)
assert terms == [4, 284, 1210, 2924]
