"""Statement review check for oeis-A135508 (claude family).

Mirrors the Lean definitions in MathsFactory/OeisA135508/Statement.lean literally
(natural-number floor division and truncated subtraction) and compares them with
the OEIS b-file (n = 1..10000), if a path to b135508.txt is given.

Also evaluates the Claim (a(p-1) = p for primes p with p-2 not prime) on the
computed range, only as a sanity check that the statement is not trivially
false at small p (p = 2, 3 included).

Usage: python experiments/oeis-A135508/claude/check_statement_terms.py [b135508.txt]
"""
import sys
from math import gcd

N = 10001  # compute x(0..N)


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return a // gcd(a, b) * b


def nat_sub(a, b):
    return a - b if a >= b else 0


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# Lean: x 0 = 0, x 1 = 1, x (n+1) = 2 * x n + Nat.lcm (x n) (n+1)  (for n+1 >= 2)
x = [0, 1]
for m in range(2, N + 1):
    x.append(2 * x[m - 1] + lcm(x[m - 1], m))


def a(n):
    # Lean: if n = 0 then 0 else (x (n+1) / x n) - 2
    if n == 0:
        return 0
    return nat_sub(x[n + 1] // x[n], 2)


terms = [a(n) for n in range(1, N)]
print("a(0..12) =", [a(n) for n in range(0, 13)])

# exactness of the division (x(n) | x(n+1)) on the range
assert all(x[n + 1] % x[n] == 0 for n in range(1, N)), "division not exact"

if len(sys.argv) > 1:
    bfile = {}
    with open(sys.argv[1]) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            k, v = line.split()
            bfile[int(k)] = int(v)
    mism = [k for k in bfile if k < N and a(k) != bfile[k]]
    print("b-file entries compared:", len([k for k in bfile if k < N]),
          "mismatches:", len(mism), mism[:10])

bad = [p for p in range(2, N) if is_prime(p) and not is_prime(p - 2) and a(p - 1) != p]
print("Claim on primes p <", N, ": counterexamples =", bad)
print("small cases: a(1) =", a(1), "(p=2), a(2) =", a(2), "(p=3)")
