# OpenAI notes for OEIS A337385

## 2026-12-26 — Round 1, statement review

- `nextPrime` selects the least prime at least `p + 1`. `S` applies it to the prime factors with multiplicity and multiplies the results. This matches the prime shift and gives `S 1 = 1` from the empty product. [OEIS A003961](https://oeis.org/A003961)
- `ArithmeticFunction.sigma 1` sums the divisors of the shifted number. Lean built both examples comparing the first 20 values of the two supporting sequences, starting at index 1. [OEIS A003961](https://oeis.org/A003961), [OEIS A003973](https://oeis.org/A003973)
- `InA337385` requires odd `k` and includes equality in the comparison with `2 * S k`. Oddness excludes `0`, so the quantifier over natural numbers has the intended positive range. `Claim` applies the divisor `255255` to every qualifying `k`, matching Pfoertner’s remark. [OEIS A337385](https://oeis.org/A337385)

The lock command succeeded after building the statement. Problem status remains `promising`. The next session can run the checker against the locked statement.
