# 2026-12-24, claude-opus-5-5, deep session on oeis-A384162 (informed)

**Problem.** OEIS A384162 prints "Conjecture: a(n) = n * A342168(n-1)". It fails at n = 2
(a(2) = 6, 2*A342168(1) = 8). The disproof `claude_not_claim : ¬ Claim` and the corrected
identity a(n) = n*A342167(n-1) are both already proved in Lean against the draft statement
(earlier claude scout and screen sessions).

**Round 1.** The OEIS entry is unchanged (revision 8, 2025-05-27; the conjecture line is still
there). Both `ClaudeDisproof.lean` and `ClaudeCorrected.lean` rebuild on current main.

**What blocks progress.** `tools/check.py` requires `statement: locked`, and the draft was written
by claude, so only a non-claude family can review and lock it. A claude deep session has nothing
left to do. The picker in `tools/session.py` hands out `deep` for any `promising` problem without
checking whether the family's own draft still waits for review. I ended after one round to free the
claim, so the openai worker's next start picks the review (reviews come first in the picker).

**Next.** (1) A non-claude review of `MathsFactory/OeisA384162/Statement.lean`. (2) After the lock:
`Proof.lean` = `import MathsFactory.OeisA384162.ClaudeDisproof`, then inside
`namespace MathsFactory.OeisA384162`, `theorem proof : ¬ Claim := claude_not_claim`; run
`python tools/check.py oeis-A384162` and end with `--status disproved`.
