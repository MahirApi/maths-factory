"""Probe for OEIS A062400 (claude scout, 2026-12-26).

a(n) = smallest multiple of n whose decimal digits are even and each digit is two more
(mod 10) than the previous digit; 0 if no such multiple exists.
Claim (Adams-Watters 2009, 'It appears'; the PARI program encodes it exactly):
a(n) = 0  <=>  25 | n  or  (16 | n and n does not divide 80).

Valid numbers ("runs") are determined by the first digit d in {2,4,6,8} and the length L:
digits d, d+2, d+4, ... (mod 10).  For a fixed d the pair (L mod 5, run mod n) evolves
deterministically, so it is periodic after at most 5n steps: scanning L <= 5n + 5 decides
exactly whether some run of first digit d is divisible by n.  This makes the check below an
exact decision for every n <= N (not a bounded search).

Also checked: the data on the page, and the witness used in the proof: for n = 2^i 5^j m with
i <= 3, j <= 1, gcd(m, 10) = 1, the run "24680" repeated k times, k = ord, is divisible by n.
Runtime: about 5 s for N = 3000.
"""
import sys
from math import gcd

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000

def run(d, L):
    return int("".join(str((d + 2 * t) % 10) for t in range(L)))

def a_key(n):
    """(length, first digit) of the least run divisible by n, or None.  Shorter runs are
    smaller, and among runs of equal length the one with the smaller first digit is smaller."""
    best = None
    for d in (2, 4, 6, 8):
        r, dig = 0, d
        for L in range(1, 5 * n + 6):
            r = (10 * r + dig) % n
            if r == 0:
                if best is None or (L, d) < best:
                    best = (L, d)
                break
            dig = (dig + 2) % 10
    return best

data = [2,2,6,4,80,6,46802,8,468,80,68024,24,468,46802,4680,80,68,468,6802,80,80246802468,
        68024,46,24,0,468,680246802,80246802468,680246802468,4680,24680246802468,0,
        680246802468024,68,802468024680,468,24680246802468,6802]
keys = [a_key(n) for n in range(1, N + 1)]
assert [run(*k[::-1]) if k else 0 for k in keys[:len(data)]] == data, "data mismatch"
for n in range(1, N + 1):
    predicted_zero = n % 25 == 0 or (n % 16 == 0 and 80 % n != 0)
    assert (keys[n - 1] is None) == predicted_zero, n
    if not predicted_zero and n not in (16, 80):  # 16 and 80 divide the run 80
        m = n
        while m % 2 == 0: m //= 2
        while m % 5 == 0: m //= 5
        M = 99999 * m
        k = 1
        while pow(10, 5 * k, M) != 1:
            k += 1
        r = 0
        for _ in range(k):  # the run "24680" * k, reduced mod n
            r = (r * 10 ** 5 + 24680) % n
        assert r == 0, ("witness", n)
print(f"OK: data, zero set = {{25|n}} u {{16|n, n not | 80}}, and the '24680'*k witness, for n <= {N}")
