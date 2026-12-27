"""OEIS A376082: period of the Leonardo numbers mod n. Is a(2k) = A001175(k) (Pisano period)?

Leonardo numbers A001595: L(0) = L(1) = 1, L(n) = L(n-1) + L(n-2) + 1, and L(n) = 2F(n+1) - 1.
The script computes both periods directly (least p > 0 with the pair of consecutive residues
back at its start; both recurrences are invertible mod n, so the sequences are purely periodic),
checks the first OEIS terms of A376082, and checks a(2k) = A001175(k) for k <= 3000.

Run: python experiments/oeis-A376082/claude/probe.py   (about 2 s)
"""


def period(step, start, m):
    s, p = step(start, m), 1
    while s != start:
        s, p = step(s, m), p + 1
    return p


def leo_step(s, m):
    a, b = s
    return (b, (a + b + 1) % m)


def fib_step(s, m):
    a, b = s
    return (b, (a + b) % m)


def a376082(n):
    return period(leo_step, (1 % n, 1 % n), n)


def pisano(n):
    return period(fib_step, (0, 1 % n), n)


if __name__ == "__main__":
    data = [1, 1, 8, 3, 20, 8, 16, 6, 24, 20, 10, 24, 28, 16, 40, 12, 36, 24, 18, 60, 16, 10,
            48, 24, 100, 28, 72, 48, 14, 40, 30, 24, 40, 36, 80, 24, 76, 18, 56, 60]
    assert [a376082(n) for n in range(1, len(data) + 1)] == data
    bad = [k for k in range(1, 3001) if a376082(2 * k) != pisano(k)]
    print("data matches; k <= 3000 with a(2k) != A001175(k):", bad)
