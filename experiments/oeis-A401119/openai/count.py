"""Count OEIS A401119 orbits. Run with Python 3.10+ from any directory."""

from array import array
from collections import Counter
from math import gcd
from time import perf_counter


def factors(m):
    p = 2
    while p * p <= m:
        if m % p == 0:
            yield p
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        yield m


def mul(x, y, poly, q):
    z = 0
    while y:
        if y & 1:
            z ^= x
        y >>= 1
        x <<= 1
        if x >= q:
            x ^= poly
    return z


def primitive(n):
    """Find a polynomial modulo which X has order 2^n-1.

    Its powers then exhaust all nonzero residues, so the quotient is a field.
    """
    q = 1 << n
    checks = [(q - 1) // p for p in factors(q - 1)]
    for poly in range(q + 1, 2 * q, 2):
        def power(k):
            x, y = 1, 2
            while k:
                if k & 1:
                    x = mul(x, y, poly, q)
                y = mul(y, y, poly, q)
                k >>= 1
            return x

        if power(q - 1) == 1 and all(power(k) != 1 for k in checks):
            return poly
    raise AssertionError(n)


def field(n):
    q = 1 << n
    poly = primitive(n)
    exp = array('I', [0]) * (q - 1)
    log = array('I', [0]) * q
    x = 1
    for i in range(q - 1):
        exp[i] = x
        log[x] = i
        x <<= 1
        if x >= q:
            x ^= poly
    assert x == 1
    return exp, log


def orbit(d, n):
    m = (1 << n) - 1
    return {(d << i) % m for i in range(n)}


def leaders(n):
    m = (1 << n) - 1
    for d in range(1, m, 2):
        if gcd(d, m) == 1 and min(orbit(d, n)) == d:
            yield d


def direct(n):
    """Reference calculation with every unit d and every nonzero step."""
    exp, log = field(n)
    m = len(exp)
    good = set()
    for d in range(1, m):
        if gcd(d, m) != 1:
            continue
        f = [0] + [exp[d * i % m] for i in log[1:]]
        maximum = max(max(Counter(f[x ^ u] ^ f[x] for x in range(m + 1)).values())
                      for u in range(1, m + 1))
        if maximum == 4:
            good.add(d)
    return good


def normalized(n):
    """One step, one exponent per orbit, one x per pair {x, x+1}."""
    exp, log = field(n)
    m = len(exp)
    pairs = [(log[x], log[x + 1]) for x in range(2, m, 2)]
    good = []
    for d in leaders(n):
        counts = {1: 1}  # {0, 1}
        for i, j in pairs:
            b = exp[d * i % m] ^ exp[d * j % m]
            c = counts.get(b, 0) + 1
            if c > 2:
                break
            counts[b] = c
        else:
            if max(counts.values()) == 2:
                good.append(d)
    return good


def prediction(n):
    if n % 4 == 2:
        t = n // 2
        return 2 * sum(gcd(i, t) == 1 for i in range(1, t + 1)) + 1
    return 3 if n % 8 else 1


if __name__ == "__main__":
    start = perf_counter()
    for n in range(3, 17):
        good = normalized(n)
        if n <= 7:
            assert direct(n) == set().union(*(orbit(d, n) for d in good))
        print(n, len(good), good, flush=True)
        if n >= 12 and n % 2 == 0:
            assert len(good) == prediction(n)
    print(f"{perf_counter() - start:.2f} seconds")
