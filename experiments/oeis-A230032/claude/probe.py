"""Probe for OEIS A230032: is every n with phi(sigma(n)) + sigma(phi(n)) < n divisible by 6?

Idea (from M. F. Hasler's comment on the entry, which treats n = 6p): try n = 2p with p a
safe prime. Then phi(n) = p - 1 = 2q (q prime) and sigma(phi(n)) = 3(q + 1) = 3(p + 1)/2,
about 0.75 n. Also sigma(n) = 3(p + 1), and 3 | p + 1 for a safe prime p > 7, so
phi(sigma(n)) = 3 phi(p + 1). The inequality becomes phi(p + 1) < (p - 3)/6, which holds when
p + 1 has enough small prime factors: the product of (1 - 1/r) over r = 2..19 is 0.1710, and
one more prime up to 37 brings it below 1/6. Since p is odd, 3 does not divide n = 2p.

The script searches p = j * 19# - 1 (19# = 9699690) for j <= 420, tests the inequality
exactly (trial-division factorizations), and prints the witnesses.

Run: python experiments/oeis-A230032/claude/probe.py   (about 2 s)
"""

from __future__ import annotations


def factor(n: int) -> dict[int, int]:
    f: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 3.3 * 10^24 (bases 2..37)."""
    if n < 2:
        return False
    bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in bases:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def phi(n: int) -> int:
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r


def sigma(n: int) -> int:
    r = 1
    for p, e in factor(n).items():
        r *= (p ** (e + 1) - 1) // (p - 1)
    return r


def in_seq(n: int) -> bool:
    return phi(sigma(n)) + sigma(phi(n)) < n


def main() -> None:
    # Sanity: the first data terms of A230032 are in the sequence.
    for t in (138594, 249474, 277194, 471234, 554394):
        assert in_seq(t), t
    primorial19 = 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19
    witnesses = []
    for j in range(1, 421):
        p = j * primorial19 - 1
        if is_prime(p) and in_seq(2 * p):
            witnesses.append((2 * p, p, j))
    print(f"{len(witnesses)} witnesses n = 2p with p = j*19# - 1, j <= 420:")
    for n, p, j in witnesses:
        print(f"  n = {n} = 2*{p}, j = {j}, n mod 6 = {n % 6}, "
              f"safe prime: {is_prime((p - 1) // 2)}, p+1 = {factor(p + 1)}")
    n = witnesses[0][0]
    s, f = sigma(n), phi(n)
    print(f"\nSmallest: n = {n} = {factor(n)}")
    print(f"  sigma(n) = {s} = {factor(s)},  phi(sigma(n)) = {phi(s)}")
    print(f"  phi(n) = {f} = {factor(f)},  sigma(phi(n)) = {sigma(f)}")
    print(f"  sum = {phi(s) + sigma(f)} < {n}: {phi(s) + sigma(f) < n};  6 | n: {n % 6 == 0}")


if __name__ == "__main__":
    main()
