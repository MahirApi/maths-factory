"""A391598: primes of the form (2x^2 + 2xy)^2 + (x^2 + y^2)^2 with 0 < y < x
(perimeter^2 + hypotenuse^2 of the triple (x^2 - y^2, 2xy, x^2 + y^2)).
Question (Gosnell, Israel, Jan 2026): does any such prime occur for more than one (x, y)?

Checks: (1) the first 37 terms match the data section; (2) no prime value below the bound
comes from two pairs (x, y); (3) every pair giving a prime has gcd(x, y) = 1 and x, y of
opposite parity (the hypotheses of the uniqueness argument in the notes).
Usage: python experiments/oeis-A391598/claude/probe.py [X]     (default X = 3000: all pairs
with 0 < y < x <= X; a pair with x > X gives a value > 5x^4, so every value below
5(X+1)^4 is covered)
Result (2026-12-25): X = 3000 (4.5 million pairs, all values below 4.05*10^14): 200699 prime
values, no repeats, 43 s.
"""
import math
import sys
import time

X = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
DATA = [1069, 1889, 3761, 5741, 9781, 27941, 58601, 79481, 114661, 118369, 127669, 182029,
        229589, 286061, 374929, 573481, 590489, 602821, 704761, 717149, 753569, 847109, 949129,
        1013681, 1131181, 1233301, 1287961, 1642709, 1738549, 1839589, 1963369, 2066161,
        2098781, 2446061, 2604769, 2665121, 2743289]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):  # deterministic below 3.3e24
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


t0 = time.time()
seen = {}
repeats = []
for x in range(2, X + 1):
    for y in range(1, x):
        v = (2 * x * x + 2 * x * y) ** 2 + (x * x + y * y) ** 2
        if is_prime(v):
            assert math.gcd(x, y) == 1 and (x + y) % 2 == 1, (x, y)
            if v in seen:
                repeats.append((v, seen[v], (x, y)))
            seen[v] = (x, y)
small = sorted(v for v in seen if v <= DATA[-1])
assert small == DATA, small[:40]
print(f"X = {X}: {len(seen)} prime values, repeats: {repeats[:5]} ({time.time() - t0:.1f} s)")
