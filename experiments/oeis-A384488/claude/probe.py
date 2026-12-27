"""Probe for OEIS A384488: are all odd terms in A000466 (numbers 4m^2 - 1)?

A384488: numbers k having a divisor d such that d - k/d is prime.
For odd k every divisor d and k/d are odd, so d - k/d is even; being prime it equals 2.
Then d = e + 2 with e = k/d odd, e = 2m - 1, and k = e(e + 2) = (2m - 1)(2m + 1) = 4m^2 - 1.
Conversely 4m^2 - 1 = (2m - 1)(2m + 1) with d = 2m + 1 gives d - k/d = 2, so every 4m^2 - 1
(m >= 1) is a term: the odd terms are exactly A000466 without its first term -1.

Checks the definition against the data and the claim for k <= 2*10^5.
Run: python experiments/oeis-A384488/claude/probe.py   (about 6 s)
"""

from __future__ import annotations


def main() -> None:
    limit = 2 * 10 ** 5
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))

    def term(k: int) -> bool:
        d = 1
        while d * d <= k:
            if k % d == 0:
                for a, b in ((d, k // d), (k // d, d)):
                    if a > b and sieve[a - b]:
                        return True
            d += 1
        return False

    data = [3, 4, 6, 8, 10, 12, 14, 15, 18, 20, 24, 26, 28, 30, 32, 35, 36, 38, 40, 42]
    assert [k for k in range(1, 43) if term(k)] == data
    odd_terms = [k for k in range(1, limit + 1, 2) if term(k)]
    a000466 = {4 * m * m - 1 for m in range(1, 501)}
    assert set(odd_terms) == {x for x in a000466 if x <= limit}
    print(f"{len(odd_terms)} odd terms below 2*10^5, exactly the numbers 4m^2 - 1 (m >= 1).")


if __name__ == "__main__":
    main()
