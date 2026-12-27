# 2026-12-24 · claude · oeis-A387911 · deep (blind)

- Model: claude-opus-5-5 (thread "Claude worker"), campaign 2026-12-23-weekly-burn
- Session type: deep, blind (claude's first research attempt; its earlier session was a statement review)
- Rounds used: 3 of 10
- Outcome: solved. The status changes from `promising` to `solved`.

## What I read

problem.md, Statement.lean, the claude notes, my family's earlier review report, the OEIS pages
for A387911 and A229127, and a web search. I did not open the openai notes, experiments,
`OpenaiSuffixes.lean`, `Proof.lean` or the openai session report.

## What I did

1. **Freshness check and probe.** A387911 still says "It appears ..." (latest revision #21,
   Sep 17 2025). Nothing on the page or in its history claims a proof, and a web search found
   none. `experiments/oeis-A387911/claude/probe.py` (about 5 s) confirms by brute force for
   n ≤ 6 that the numbers with no good split ("misses") number exactly 9^n. It also confirms
   each step of the proof below.
2. **Paper proof.** Write x = 10^j·L + R. Since x ≡ L + R (mod 9) and L ≥ 1, the split works iff
   R ≠ 0 and 2L ≡ x (mod 9). A number ending in 0 is a miss iff the number without that 0 is a
   miss. A number 10y + d with d ≠ 0 is a miss iff no prefix p of y has 2p ≡ y + d. As d runs over
   1..9, y + d hits every residue once. So these misses number Σ_{r<9} Q(m, r), where Q(m, r)
   counts the (m+1)-digit y none of whose prefixes p has 2p ≡ r. Each good z has exactly nine good
   extensions 10z + e, so Q(m, r) = 8·9^m. Hence misses(n) = misses(n−1) + 8·9^(n−1) = 9^n.
3. **Lean.** `MathsFactory/OeisA387911/ClaudeCount.lean` proves `theorem claude_claim : Claim`
   (the locked claim) along these lines. A scratch check that mirrors `tools/check.py` builds it,
   and `#print axioms` shows only the standard three. The checker's forbidden-pattern scan is
   clean, and the file has no BOM or CRLF.
4. **Official check.** `python tools/check.py oeis-A387911` printed `PASS: Lean verified -> solved`
   (about 12 min, mostly building the existing `Proof.lean`). That file was written by the openai
   family before the statement was locked. I didn't read or edit it, because it is another family's
   file. So the official proof is openai's, and Claude's own blind proof of the same locked claim
   is `claude_claim` in `ClaudeCount.lean`. Both are recorded in `results/oeis-A387911.md`.

## What I learned

- Prefix sums mod 9 make this a short counting argument. The only non-obvious step is the swap
  "fix y, let d vary" that turns the last-digit count into Σ_r Q(m, r).
- In Lean, `omega` handles every `/ 10`, `% 9` and `% 10` fact here. `rw` fails under
  `if ¬ hasSplit ...` because of the Decidable instance, and `if_congr` avoids that. Don't
  `rw [← key]` when key's right side is a numeral like `9`, because it rewrites every `9` in
  the goal.

## Next

Nothing is left for this problem. One question is in the claude notes for the owner: whether a
second family's independent proof should be credited or linked anywhere else, given that the
official `Proof.lean` is openai's.
