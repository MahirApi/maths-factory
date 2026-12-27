"""A381699 question: "if n is even, but not a multiple of 10, is there always a multiple k*n for
which the last digit is the only even digit?" (Ali Sada and M. F. Hasler, Mar 2025).

1. Breadth-first search: for every even n <= N0 with 10 not dividing n, find the least multiple
   N > n of n whose decimal digits are all odd except the last one. (Uses residues mod n, so it
   always terminates when such a multiple exists; it reports any n where none exists.)
2. The explicit construction from the claude notes, run for every even n <= N1 (10 not dividing
   n), with an independent check of divisibility and digits:
   n = 2^a * m, m coprime to 10.  N = P * 10^a + 10 * Y + 2, where
   - Y has a - 1 odd digits and 5 Y + 1 == 0 (mod 2^(a-1))  (lemma: odd-digit numbers with j
     digits hit every odd residue mod 2^j; built digit by digit),
   - P has digits 1 and 3 only (P = repunit(K) + 2 * B, B a 0/1 number with c ones at positions
     that are multiples of e = ord_m(10), so P == repunit(K) + 2c (mod m)), chosen so that m | N.
Usage: python experiments/oeis-A381699/claude/probe.py [N0] [N1]   (defaults 20000 and 400;
about 20 s). Standard library only.
"""
import sys

sys.set_int_max_str_digits(0)

N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
N1 = int(sys.argv[2]) if len(sys.argv) > 2 else 400


def good(N):
    s = str(N)
    return int(s[-1]) % 2 == 0 and all(int(c) % 2 == 1 for c in s[:-1])


def least(n):
    # numbers 10*X + d with X having only odd digits (X may be empty), d even; BFS by length,
    # increasing order within a length; prune repeated residues of X (a smaller X with the same
    # residue mod n and the same length was seen first, and longer X are larger).
    for d in (2, 4, 6, 8):
        if d > n and d % n == 0:
            return d
    frontier = [(x, x % n) for x in (1, 3, 5, 7, 9)]
    seen = set()
    best = None
    while frontier:
        for X, r in frontier:
            for d in (0, 2, 4, 6, 8):
                if (10 * r + d) % n == 0 and 10 * X + d > n:
                    cand = 10 * X + d
                    best = cand if best is None else min(best, cand)
        if best is not None:
            return best
        nf = []
        for X, r in frontier:
            for c in (1, 3, 5, 7, 9):
                r2 = (10 * r + c) % n
                if r2 not in seen:
                    seen.add(r2)
                    nf.append((10 * X + c, r2))
        frontier = nf
    return None


def odd_digit_residue(t, j):
    """j-digit number with odd digits, == t (mod 2^j), t odd (j >= 1)."""
    Y = 1  # one digit, == t (mod 2)
    for i in range(1, j):
        # Y has i digits, Y == t (mod 2^i); prepend an odd digit: adds 2^i (mod 2^(i+1)).
        if (Y + 2 ** i - t) % 2 ** (i + 1) != 0:
            # change the top digit of Y by 2 (stays odd): changes Y by 2 * 10^(i-1) == 2^i
            top = Y // 10 ** (i - 1)
            top = top + 2 if top <= 7 else top - 2
            Y = top * 10 ** (i - 1) + Y % 10 ** (i - 1)
        Y = 1 * 10 ** i + Y
        assert (Y - t) % 2 ** (i + 1) == 0
    assert len(str(Y)) == j and all(int(c) % 2 for c in str(Y)) and (Y - t) % 2 ** j == 0
    return Y


def construct(n):
    a, m = 0, n
    while m % 2 == 0:
        a, m = a + 1, m // 2
    assert a >= 1 and m % 5 != 0
    if a >= 2:
        j = a - 1
        t = (-pow(5, -1, 2 ** j)) % 2 ** j  # 5 t + 1 == 0 (mod 2^j); t is odd
        Y = odd_digit_residue(t, j)
    else:
        Y = 0  # no digits between P and the final 2
    tail = 10 * Y + 2  # a digits: the a - 1 digits of Y, then 2 (for a = 1 just "2")
    assert tail % 2 ** a == 0
    e = 1
    while pow(10, e, m) != 1 % m:
        e += 1
    K = e * m + e  # length of P; at least e*m so that c can be any value 0..m-1
    rep = (10 ** K - 1) // 9
    target = (-tail * pow(10, -a, m)) % m if m > 1 else 0  # need P == target (mod m)
    c = ((target - rep) * pow(2, -1, m)) % m if m > 1 else 0
    B = sum(10 ** (e * i) for i in range(c))
    P = rep + 2 * B
    N = P * 10 ** a + tail
    assert N % n == 0 and N > n and good(N), n
    return N


fails = [n for n in range(2, N0 + 1, 2) if n % 10 and least(n) is None]
print("BFS: even n <=", N0, "not divisible by 10 without a multiple:", fails)
for n in range(2, N1 + 1, 2):
    if n % 10:
        construct(n)
print("construction verified for every even n <=", N1, "not divisible by 10")
print("examples:", {n: least(n) for n in (4, 8, 16, 32, 64, 82, 128, 1024)})
