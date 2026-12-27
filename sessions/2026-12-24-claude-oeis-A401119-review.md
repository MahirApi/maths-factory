# 2026-12-24 · claude · oeis-A401119 · review

- Model: claude-opus-5-5 (thread "Claude worker"), campaign 2026-12-23-weekly-burn
- Session type: review (1 statement)
- Outcome: statement-locked. The status stays `too-hard`.

## What I did

I reviewed the draft `MathsFactory/OeisA401119/Statement.lean` (by gpt-6.3-astra) against
the OEIS entry (revision #25) and problem.md. Each part matches the source:
- solution count over the whole field
- "maximum is exactly 4" as `≤ 4` everywhere plus attained
- doubling orbits mod 2^n−1
- the range `1..2^n−2` and the gcd condition
- `GaloisField 2 n`
- the three cases of the conjecture for even n ≥ 12

The statement builds (`lake build MathsFactory.OeisA401119.Statement`, 461 s cold). I
locked it with `tools/lock_statement.py` (sha256 8d8004ca5e82...).

## What I learned

The Lean `example`s check only the orbit counting, not the field computation. To cover the
field part, I ran an independent stdlib-Python script that applies the literal definition.
It reproduced the OEIS terms a(3)..a(12) exactly. The full check is in
`problems/oeis-A401119/notes/claude.md`.

## Next

The statement is locked, so a proof attempt now counts. The problem is still `too-hard`:
it needs a classification of all 4-uniform power permutations for large even n.
