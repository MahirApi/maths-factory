"""Probe for oeis-A387911 (claude, blind).

Checks, by brute force over all n-digit numbers:
  * count(n) = 9*10^(n-1) - 9^n  (the claim), i.e. misses(n) = 9^n;
  * misses ending in 0 are exactly 10 * (misses of length n-1);
  * for each residue r, Q(m, r) = #{(m+1)-digit y : no prefix p of y has 2p = r mod 9} = 8*9^m;
  * misses of length m+2 ending in a nonzero digit number 8*9^(m+1).
Definitions follow MathsFactory/OeisA387911/Statement.lean.
Range: n <= 6 (runtime a few seconds).
"""


def dr(x):
    return 0 if x == 0 else 1 + (x - 1) % 9


def has_split(n, x):
    return any(dr(x // 10**j) == dr(x % 10**j) for j in range(1, n))


def main():
    for n in range(1, 7):
        xs = range(10 ** (n - 1), 10**n)
        miss = [x for x in xs if not has_split(n, x)]
        hits = len(xs) - len(miss)
        assert len(miss) == 9**n, (n, len(miss))
        if n > 1:
            assert hits == 9 * 10 ** (n - 1) - 9**n
            prev = {x for x in range(10 ** (n - 2), 10 ** (n - 1)) if not has_split(n - 1, x)}
            zero_end = {x for x in miss if x % 10 == 0}
            assert zero_end == {10 * y for y in prev}
            nonzero_end = [x for x in miss if x % 10 != 0]
            assert len(nonzero_end) == 8 * 9 ** (n - 1)
        print(f"n={n}: misses={len(miss)}=9^{n}, hits={hits}")
    for m in range(0, 5):
        for r in range(9):
            q = sum(
                1
                for y in range(10**m, 10 ** (m + 1))
                if all((2 * (y // 10**i)) % 9 != r for i in range(m + 1))
            )
            assert q == 8 * 9**m, (m, r, q)
    print("Q(m, r) = 8*9^m for m <= 4, all r < 9")


if __name__ == "__main__":
    main()
