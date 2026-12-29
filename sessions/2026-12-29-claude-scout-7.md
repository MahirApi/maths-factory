# Scout: scout by claude-opus-5-5

Outcome: scouted. Status: untried.

## Rounds

- Round 1: Added oeis-A361198 (priority 7: obscurity 3, small 2, speed 2). Rémy Sigrist's 'Empirically' rule says the sibling of n in the A082850 level tree is n with the lowest nonzero skew-binary digit d replaced by 3-d. Freshness: no hit on the OEIS history, Left to Solve (statement and proof files 404), agentic-conjectures, aiXiv, Epoch's list or a GitHub web search; no gh code search was possible. Probe (experiments/oeis-A361198/claude/probe.py, 150 s) confirms the rule from the definition for every n <= 2^21-2, with no counterexample. The notes give a short informal induction proof over S(m) = S(m-1) S(m-1) m. Dropped: A328564 (proved by Fried, arXiv:2607.24832); A293688, A390871 and A402459 (already on Left to Solve); A361827 (too structural); and prime-representation conjectures. No Statement.lean or Lean proof was written.

## Automatic checks

none

The referee is a separate claude-opus-5-6 call with no shared context. It is the same model family, so it is not a statement review.

## Next

Screen oeis-A361198. Write a draft Statement.lean: A082850 via its closed recursion, the j-th node of a level via Nat.nth with the sibling at index j xor 1, and canonical skew-binary digits, or the equivalent n ± (2^L - 1) form with the source wording quoted. Then formalize the induction on S(m).
