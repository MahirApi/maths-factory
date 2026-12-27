# Statement review

## Round 1 — 2026-12-26

Compared `Statement.lean` with `problem.md` and the original OEIS entries. There is no upstream Lean statement.

- `Claim` includes every natural `k ≥ 1` and compares the Leonardo period modulo `2 * k` with the Fibonacci period modulo `k`. Both OEIS period sequences start at modulus 1. [A376082](https://oeis.org/A376082), [A001175](https://oeis.org/A001175)
- `leonardo` starts at index 0 with two ones and adds 1 to the sum of the previous two terms, as specified. `Nat.fib` uses the index-0 convention with initial values 0 and 1. [A001595](https://oeis.org/A001595), [A000045](https://oeis.org/A000045)
- The periods in the definition are positive and require equal residues at every index from 0. Both residue-pair transitions are invertible for positive moduli, so every initial pair returns and the infimum is the least positive period. The Leonardo table referenced by A376082 also starts each row at index 0. The Pisano first-pair formulation agrees with the all-indices definition by the recurrence, including modulus 1, where 0 and 1 have the same residue. [A376081](https://oeis.org/A376081), [A001175](https://oeis.org/A001175)
- The examples match the first 18 Leonardo values and the first 10 terms of each period sequence as listed on OEIS. The draft matches the conjecture.
- The statement build passed, and `lock_statement.py` locked the reviewed file with hash prefix `15101f22dd44e2c9`.
