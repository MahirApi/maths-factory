r"""Probe for OEIS A319478 (claude scout, 2026-12-26).

A319478(n): least base b > 1 such that n * n can be computed without carry by long
multiplication. Comment (Remy Sigrist, Nov 2018): "Apparently, a(n) is also the least base b > 1
where the square of the digital sum of n equals the digital sum of the square of n."

carry_free_pari(n, b) transcribes the PARI program on the page literally:
  d = digits(n, b) (most significant first; [0] for n = 0); require vecmax(d)^2 < b; then for
  i = #d down to 1: s = s \ b; t = d[i]*n; require sumdigits(s+t) == sumdigits(s)+sumdigits(t);
  s += t.
carry_free_cols(n, b): every column sum c_k = sum_{i+j=k} d_i d_j is < b.
dsum_ok(n, b): sumdigits(n, b)^2 == sumdigits(n^2, b).

Checks for 0 <= n <= N: the data; and for every base 2 <= b <= BMAX(n) the three predicates
agree (so in particular the least bases agree). BMAX(n) = max(a(n), 40) + 5.
Runtime: about 20 s. Standard library only.
"""

N = 20000

DATA = [2, 2, 2, 3, 2, 4, 5, 5, 2, 3, 3, 5, 3, 6, 7, 7, 2, 4, 9, 9, 4, 4, 10, 11, 11, 5, 5, 3, 3,
        13, 3, 3, 2, 11, 11, 5, 3, 3, 6, 13, 13, 13, 6, 6, 6, 15, 15, 15, 6, 7, 5, 5, 17, 17, 18, 5,
        7, 7, 7, 19, 19, 20, 20, 7, 2, 4, 8, 22, 4, 4, 17, 23, 6, 6, 8, 24, 19, 19, 6]


def digits(n, b):  # most significant first, like PARI
    if n == 0:
        return [0]
    d = []
    while n:
        d.append(n % b)
        n //= b
    return d[::-1]


def sumdigits(n, b):
    s = 0
    while n:
        s += n % b
        n //= b
    return s


def carry_free_pari(n, b):
    d = digits(n, b)
    if max(d) ** 2 >= b:
        return False
    s = 0
    for i in range(len(d) - 1, -1, -1):
        s //= b
        t = d[i] * n
        if sumdigits(s + t, b) != sumdigits(s, b) + sumdigits(t, b):
            return False
        s += t
    return True


def carry_free_cols(n, b):
    d = digits(n, b)[::-1]
    for k in range(2 * len(d) - 1):
        if sum(d[i] * d[k - i] for i in range(len(d)) if 0 <= k - i < len(d)) >= b:
            return False
    return True


def dsum_ok(n, b):
    return sumdigits(n, b) ** 2 == sumdigits(n * n, b)


def a(n):
    b = 2
    while not carry_free_pari(n, b):
        b += 1
    return b


if __name__ == "__main__":
    print("data match:", [a(n) for n in range(len(DATA))] == DATA)
    bad = []
    for n in range(N + 1):
        an = a(n)
        for b in range(2, max(an, 40) + 6):
            x, y, z = carry_free_pari(n, b), carry_free_cols(n, b), dsum_ok(n, b)
            if not (x == y == z):
                bad.append((n, b, x, y, z))
    print(f"n <= {N}, all bases up to max(a(n), 40) + 5: disagreements = {bad[:10]}")
