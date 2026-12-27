# Statement review

## Round 1 · 2026-12-26

Compared `Statement.lean` with [OEIS A384233](https://oeis.org/A384233/internal), [A006005](https://oeis.org/A006005), and [A061345](https://oeis.org/A061345). There is no upstream Lean statement.

- A384233 ranges over positive integers. For each one, 1 belongs to the finite set of odd noncomposite divisors, so its supremum gives the largest divisor in that set. The predicate for those divisors matches A006005.
- Membership in `m.divisors` and the count of strictly smaller divisors plus one give the divisor's position in increasing order. This matches the source's convention, including the fifth divisor of 42.
- `Nat.nth` counts from zero. The draft uses `n - 1` for row `n` of `T` and `n` for A061345, whose term at index zero is 1. Both lists are in increasing order. `Odd m ∧ IsPrimePow m` gives exactly the positive powers of odd primes because a positive power of an even prime is even.
- The claim fixes column 2 and covers exactly `n ≥ 1`, as in the source. All six table values and the three A061345 values in the Lean examples match the published data.

`tools/lock_statement.py` built the statement and recorded its lock. The proof can now be checked against the locked statement in a later session.
