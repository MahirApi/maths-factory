"""Deep round 2 probe for OEIS A400369 (claude): a direct (no chaining) rule for the top window.

Family B values r = C(A,2) + C(B,2) + c with c <= A, c <= B, A <= J, A + B <= J + c.
Top window: r = C(J,2) - D, 0 <= D <= J-2 (enough, since R_J grows with J).

Direct rule.  Put R = r + J and let a be the largest with a^2 + a <= R, y = R - a^2 - a
(so 0 <= y <= 2a+1).
 * even (y <= a):   A = a+i, B = a-i, c = c' + 2a - J, with y = i^2 + c', c' <= J-a-i.
 * odd  (y >= a+1): A = a+1+i, B = a-i, c = c' + 2a+1-J, with y-a-1 = i(i+1) + c',
                    c' <= J-a-i-1.
Analytic sufficient condition (proved on paper): with I = (J-a)//3 >= 1,
   2a >= J,  I*I - I >= 2a - J,  a + 1 + I <= J,  for both extreme a of the window.

Prints the J where the direct rule (with exact search over i) fails, and the J where the
analytic condition fails.
Run: python experiments/oeis-A400369/claude/deep2.py [JMAX]   (JMAX=2000: a few seconds)
"""
from math import comb, isqrt
import sys


def floor_a(R):
    a = (isqrt(4 * R + 1) - 1) // 2
    while (a + 1) * (a + 2) <= R:
        a += 1
    while a * (a + 1) > R:
        a -= 1
    return a


def direct(J, r):
    R = r + J
    a = floor_a(R)
    y = R - a * a - a
    if y <= a:
        for i in range(0, a + 1):
            cp = y - i * i
            if cp < 0:
                break
            A, B, c = a + i, a - i, cp + 2 * a - J
            if c >= 0 and cp <= J - a - i and A <= J:
                return (A, B, c)
    else:
        z = y - a - 1
        for i in range(0, a + 1):
            cp = z - i * (i + 1)
            if cp < 0:
                break
            A, B, c = a + 1 + i, a - i, cp + 2 * a + 1 - J
            if c >= 0 and cp <= J - a - i - 1 and A <= J:
                return (A, B, c)
    return None


def check(J, r, w):
    A, B, c = w
    return (A <= J and c <= A and c <= B and A + B <= J + c and c >= 0 and B >= 0
            and comb(A, 2) + comb(B, 2) + c == r)


def analytic(J):
    lo = comb(J, 2) - (J - 2) + J
    hi = comb(J, 2) + J
    for R in (lo, hi):
        a = floor_a(R)
        I = (J - a) // 3
        if not (I >= 1 and 2 * a >= J and I * I - I >= 2 * a - J and a + 1 + I <= J):
            return False
    return True


def main():
    JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    dfail = []
    afail = []
    for J in range(3, JMAX + 1):
        ok = True
        for D in range(0, J - 1):
            r = comb(J, 2) - D
            w = direct(J, r)
            if w is None or not check(J, r, w):
                ok = False
                break
        if not ok:
            dfail.append(J)
        if not analytic(J):
            afail.append(J)
    print("direct rule fails at J =", dfail)
    print("analytic condition fails at J =", afail[:50], "... max", max(afail) if afail else None)


if __name__ == "__main__":
    main()
