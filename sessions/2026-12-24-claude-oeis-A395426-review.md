# 2026-12-24 · claude · oeis-A395426 · review

- Model: claude-opus-5-5 (thread "Claude worker"), campaign 2026-12-23-weekly-burn
- Session type: review (1 statement)
- Outcome: statement-locked. The status stays `untried`.

## What I did

I reviewed the draft `MathsFactory/OeisA395426/Statement.lean` (by gpt-6.3-astra) against
the OEIS entry (revision #26, including its Rust program) and problem.md. Each part matches
the source:
- all subsets of an n x k grid, with the empty pattern included
- classes up to translation with no wraparound, rotation or reflection. The file proves
  `rooted_eq_iff`: codes are equal exactly when one pattern is a translate of the other.
- the triangle range 1 <= k <= n
- the formula moved into ℕ by putting both negative terms on the left. Here `n - 1` and
  `k - 1` cannot truncate.

The statement builds (`lake build MathsFactory.OeisA395426.Statement`, 49 s). I locked it
with `tools/lock_statement.py` (sha256 a3991d8fc672...). I did not open the openai notes or
`OpenaiRepresentatives.lean`.

## What I learned

The Lean `example`s cover only T(1,1), T(2,1) and T(2,2). To check more terms, I ran an
independent stdlib-Python copy of the Lean definition
(`experiments/oeis-A395426/claude/check_statement_defs.py`). It reproduced all 13 OEIS terms
with n*k <= 15. The displayed formula matches all 26 OEIS terms. Details are in
`problems/oeis-A395426/notes/claude.md`.

## Next

The statement is locked, so a proof attempt now counts. It looks short. Each nonempty class
has a unique translate touching row 0 and column 0, and inclusion-exclusion then gives the
formula. A screen session should try to formalize this.
