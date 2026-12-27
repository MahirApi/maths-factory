# OpenAI notes for OEIS A328567

## 2026-12-26, review round 1

Reviewed the Claude draft of `Statement.lean` against `problem.md`, [OEIS A328567](https://oeis.org/A328567), and [OEIS A070940](https://oeis.org/A070940). There is no upstream Lean statement.

- Both sequences start at 1. `Good` requires a positive multiple of `n` and a single deletion at an index strictly inside the binary expansion. The prefix of the least-significant-first digit list through that index is all zero exactly when the selected digit is a trailing zero. Deleting the leading `1` is permitted if the result is nonzero, as illustrated by the entry's example for `9`. The result must also be divisible by `n`.
- `a` takes the minimum of the qualifying naturals. The OEIS entry explains why the set is nonempty for positive `n`. The draft checks the first 16 minima, including `a 3 = 21`.
- Dropping zeros from the start of the least-significant-first list removes exactly the zeros after the last `1` in ordinary binary notation. The draft matches A070940's definition and data. Its definition also agrees with the entry's expression `A070939(n) - A007814(n)`. The intervening floor-log expression on that page omits the `+1` needed for the binary digit count.
- `Claim` covers all `n ≥ 1`. For those `n`, `a n` is divisible by `n`, so the multiplication form is equivalent to the entry's quotient formula. The power is at least 2, so subtracting 1 in the naturals does not truncate.

Lean built the statement module and its examples. `tools/lock_statement.py` locked the reviewed draft (SHA-256 prefix `306b397ad5d417ad`). The full proof check remains for a later session.
