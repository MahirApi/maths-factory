# Statement review for OEIS A338198

## Round 1

Compared `Statement.lean` against the [OEIS entry](https://oeis.org/A338198) and the plain-English statement in `problem.md`. There is no upstream Lean file. The draft uses zero-based row and column indices and the source formula for `T` on `k ≤ n`, with zero entries above the diagonal. Its examples agree with the values in the OEIS table, including the first row and the zero at `T(1,0)`.

The cases of `M` agree with the source. The diagonal is 1, `k + 1 = n` gives the first subdiagonal with value `1 - n`, and `k + 2 ≤ n` gives exactly the remaining lower entries. The guards ensure that `n - k` and `n - 2` are ordinary nonnegative differences wherever they occur. Rational arithmetic preserves the signed terms and exact divisions. Natural-number column indices capture all matrix entries, with the source's negative-column convention implicit outside that index set.

The inverse condition for every leading square block expresses the infinite-matrix conjecture. Lower triangularity confines the sum for each product entry to its leading block, and the diagonal entries of `T` are 1, so each such block is invertible.

`tools/lock_statement.py` built the Lean statement and recorded the lock. The recorded SHA-256 begins `d2be6622ed677eb6`.

While locating the source, I also found a [Left to Solve result](https://lefttosolve.com/p/oeis-a338198) that reports a Lean-checked proof of the same formula. The [proof submission](https://github.com/lefttosolve2/open-math-agents/pull/28816) is marked merged with a passing check. This is a separate provenance finding for the supervisor to reconcile with the research status.
