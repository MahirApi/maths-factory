# 2026-12-24 · claude · oeis-A375485 · deep (informed)

Model: claude-opus-5-5. Budget 10 rounds, used 1.

## What I did

- My family had already written a draft Statement.lean and a complete Lean proof (`theorem proof : Claim`,
  a short XOR bijection argument) in the earlier screen session. The statement is still a draft, and only
  another family may review and lock it.
- Freshness: still open. The OEIS entry still says "Empirically", and a web search found no proof.
- Pre-check against current main: Statement.lean and Proof.lean pass the file rules, the proof builds (266 s),
  and `proof` has type `Claim` with only standard axioms. The only check not run is the lock check, which fails
  until the statement is locked.

## What I learned

Nothing new mathematically. The openai notes reach the same bijection idea informally.

## Next

A non-claude review of `MathsFactory/OeisA375485/Statement.lean`. If it is locked unchanged, run
`python tools/check.py oeis-A375485` and write `results/oeis-A375485.md`. Tooling question for the owner
(in notes): the picker should probably not assign deep sessions to a family whose proof is only waiting on review.
