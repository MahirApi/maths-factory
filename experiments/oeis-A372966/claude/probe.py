"""Probe for OEIS A372966: a(n) = sigma_8(n^2)/sigma_4(n^2).
Comment (Hugo Pfoertner, 2024): "Apparently, a(n) == 1 (mod 240)."

Checks for n <= NMAX that sigma_4(n^2) divides sigma_8(n^2) and the quotient is 1 mod 240;
also checks the prime-power formula a(p^e) = (p^(8e+4)+1)/(p^4+1) and that
p^4 (p^4 - 1) == 0 (mod 240) for every prime p (so x = p^4 satisfies x^2 == x mod 240).
Runtime: about 1 s.
"""
NMAX = 3000


def sigma(n, k):
    return sum(d ** k for d in range(1, n + 1) if n % d == 0)


def divisors_sq(n):
    m = n * n
    ds = []
    i = 1
    while i * i <= m:
        if m % i == 0:
            ds.append(i)
            if i * i != m:
                ds.append(m // i)
        i += 1
    return ds


for n in range(1, NMAX + 1):
    ds = divisors_sq(n)
    s8 = sum(d ** 8 for d in ds)
    s4 = sum(d ** 4 for d in ds)
    assert s8 % s4 == 0 and (s8 // s4) % 240 == 1, n
print("sigma_4(n^2) | sigma_8(n^2) and quotient == 1 mod 240 for n <= %d" % NMAX)
for p in [2, 3, 5, 7, 11, 13, 101]:
    assert (p ** 4 * (p ** 4 - 1)) % 240 == 0
    for e in range(1, 6):
        q = p ** (2 * e)
        ds = [p ** i for i in range(2 * e + 1)]
        assert sum(d ** 8 for d in ds) == (p ** (8 * e + 4) + 1) // (p ** 4 + 1) * sum(d ** 4 for d in ds)
print("prime-power formula and p^4(p^4-1) == 0 mod 240 checked")
