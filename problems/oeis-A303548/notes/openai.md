# OpenAI notes for A303548

## 2026-12-26, review round 1

- [OEIS A303548](https://oeis.org/A303548) starts at `n = 1` and states the doubling formula. `Claim` requires `a (2 * n) = 2 * a n` for every natural `n` with `1 ? n`.
- `A000120` sums the binary digits, matching [OEIS A000120](https://oeis.org/A000120). The definition of `d` takes the minimum of a nonempty set of natural distances and uses the inclusive weight bound `? h`. For `h, n ? 1`, a power of two at most `n` has weight one and is closer to `n` than zero, so allowing zero among candidates preserves the minimum.
- `Finset.Icc 1 n` includes exactly the positive indices through `n`. Binary weight is at most `n`, so every omitted term vanishes with `n` as a candidate. The finite search in the examples guards `n - k` with `k ? n` and includes the upper candidate `n + k`. The statement uses no division.
- Compared all 78 listed A303548 terms and 16 initial A000120 terms with the OEIS entries. The worked example at `n = 42` also matches the source.
- Lean built `Statement.lean`, including its example checks, and `tools/lock_statement.py` locked the exact draft. The problem remains `promising` pending the separate proof check.
