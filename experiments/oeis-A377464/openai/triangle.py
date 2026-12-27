"""Test a binary recurrence against both halves of the OEIS sum separately."""

from math import comb
from time import perf_counter


def probe(limit):
    # Bit k of row[r] stores the parity of binomial(r,k), by Pascal's rule.
    row = [1]
    for _ in range(limit):
        row.append(row[-1] ^ (row[-1] << 1))
    # Bit i of col[k] is binomial(i,k) mod 2.
    col = [sum(((r >> k) & 1) << i for i, r in enumerate(row))
           for k in range(limit + 1)]
    halves = []
    targets = 0
    for m, bits in enumerate(row):
        all_pairs = disjoint = 0
        for j in range(m):
            lo = bits & ((1 << j) - 1)
            all_pairs += ((bits >> j) & 1) * lo.bit_count()
            disjoint += (lo & col[m - j]).bit_count()
        pair = all_pairs % 2, disjoint % 2
        if m <= 80:
            exact = sum(comb(m, i) * (comb(m, j) - comb(i, m - j))
                        for j in range(m) for i in range(j))
            assert exact % 2 == pair[0] ^ pair[1]
        if m:
            t = m // 2
            x, y = halves[t]
            expected = (x, y) if m % 2 == 0 else (int(t > 0), y ^ int(t > 0))
            assert pair == expected, (m, pair, expected)
        w = m.bit_count()
        assert pair == (int(w >= 2), (w - int(m > 0)) % 2)
        if w >= 3 and w % 2:
            targets += 1
            assert pair[0] ^ pair[1] == 1
        halves.append(pair)
    print(f"Both recurrences hold for m = 0..{limit}, {targets} target inputs.")


if __name__ == "__main__":
    start = perf_counter()
    probe(2047)
    print(f"{perf_counter() - start:.3f} s")
