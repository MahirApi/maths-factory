"""Probe for OEIS A371569 (scout, claude-opus-5-5, 2027-01-02).

Question in the entry: primes p for which the recurrence
x(k) = x(k-1)+x(k-2)+x(k-3)+x(k-4)+x(k-5) (mod p) has the same minimal period for
every nonzero initial condition, while C(z) = z^5-z^4-z^3-z^2-z-1 is reducible mod p.
"In each of the first 2000 terms, C splits into linear factors (mod p). Are there any
where it does not?"

Part 1: brute force over all p^5 - 1 nonzero initial vectors for p in {2,3,5,7}:
        record whether the period is single and the factor-degree pattern of C mod p.
Part 2: for primes p < 10^5, distinct-degree factorization of C mod p.  For every
        reducible, non-split pattern, show the period is not single: the part of C
        made of linear factors divides z^(p-1) - 1, while the part made of factors of
        degree d >= 2 does not (its roots lie outside F_p), so vectors killed by the
        two parts have different periods.
Standard library only.  Runtime: about 1 minute.
(For p = 2 the polynomial is not squarefree, so its degree pattern is not meaningful;
the 1x(1,4)+(1,1) pattern in Part 2 is the one prime where C has a repeated root.)
"""
import itertools

C = [1, 1, 1, 1, 1]  # x(k) = sum of previous five


def primes(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


# ---- polynomials mod p: lists of coefficients, lowest degree first ----
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def pmod(a, m, p):
    a = a[:]
    trim(a)
    inv = pow(m[-1], p - 2, p)
    while len(a) >= len(m):
        c = a[-1] * inv % p
        s = len(a) - len(m)
        for i, mi in enumerate(m):
            a[s + i] = (a[s + i] - c * mi) % p
        trim(a)
    return a


def pmul(a, b, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return r


def psub(a, b, p):
    n = max(len(a), len(b))
    r = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return trim(r)


def pgcd(a, b, p):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, pmod(a, b, p)
    if a:
        inv = pow(a[-1], p - 2, p)
        a = [x * inv % p for x in a]
    return a


def pdiv(a, m, p):
    a = trim(a[:])
    q = [0] * max(1, len(a) - len(m) + 1)
    inv = pow(m[-1], p - 2, p)
    while len(a) >= len(m):
        c = a[-1] * inv % p
        s = len(a) - len(m)
        q[s] = c
        for i, mi in enumerate(m):
            a[s + i] = (a[s + i] - c * mi) % p
        trim(a)
    return trim(q)


def ppowmod(base, e, m, p):
    r, b = [1], pmod(base, m, p)
    while e:
        if e & 1:
            r = pmod(pmul(r, b, p), m, p)
        b = pmod(pmul(b, b, p), m, p)
        e >>= 1
    return r


def charpoly(p):
    # z^5 - z^4 - z^3 - z^2 - z - 1, lowest degree first
    return [(-1) % p] * 5 + [1]


def ddf(f, p):
    """distinct-degree factorization: list of (d, product of irreducible factors of degree d)"""
    out, d, h = [], 1, [0, 1]
    f = f[:]
    while len(f) - 1 >= 2 * d:
        h = ppowmod(h, p, f, p)
        g = pgcd(f, psub(h, [0, 1], p), p)
        if len(g) > 1:
            out.append((d, g))
            f = pdiv(f, g, p)
            h = pmod(h, f, p)
        d += 1
    if len(f) > 1:
        out.append((len(f) - 1, f))
    return out


def squarefree(f, p):
    df = trim([(i * f[i]) % p for i in range(1, len(f))])
    return len(pgcd(f, df, p)) == 1


# ---- Part 1: brute force periods ----
def periods(p):
    seen = set()
    for v in itertools.product(range(p), repeat=5):
        if any(v):
            s, t = v, 0
            while True:
                s = s[1:] + (sum(s) % p,)
                t += 1
                if s == v:
                    break
            seen.add(t)
    return seen


print("Part 1 (brute force):")
for p in (2, 3, 5, 7):
    per = periods(p)
    degs = [(d, (len(g) - 1) // d) for d, g in ddf(charpoly(p), p)]
    print(f"  p={p}: periods {sorted(per)} single={len(per) == 1} degree pattern (deg, count) {degs} squarefree={squarefree(charpoly(p), p)}")

# ---- Part 2 ----
from collections import Counter
pats = Counter()
nonsplit_reducible = 0
for p in primes(10**5):
    if p == 2:
        continue
    f = charpoly(p)
    parts = ddf(f, p)
    degs = tuple((d, (len(g) - 1) // d) for d, g in parts)
    pats[degs] += 1
    irreducible = degs == ((5, 1),)
    split = all(d == 1 for d, _ in degs) and sum(c for _, c in degs) == 5
    if not irreducible and not split:
        nonsplit_reducible += 1
        # linear part (if any) has all roots in F_p: divides z^(p-1)-1
        for d, g in parts:
            r = ppowmod([0, 1], p - 1, g, p)
            if d == 1:
                assert r == [1], (p, degs)
            else:
                assert r != [1], (p, degs)
        # patterns without a linear factor: only 2+3 is possible for degree 5
        if all(d >= 2 for d, _ in degs):
            assert sorted(d for d, _ in degs) == [2, 3], (p, degs)
            # a common period T would divide p^2-1 and p^3-1, hence p-1; but the
            # degree-2 part does not divide z^(p-1)-1 (checked above)
print("Part 2: factor-degree patterns (deg, count) for odd primes < 10^5:")
for k, v in sorted(pats.items(), key=lambda kv: -kv[1]):
    print("  ", k, v)
print("  reducible but not split:", nonsplit_reducible, "; none can have a single period")
