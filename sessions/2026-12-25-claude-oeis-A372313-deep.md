# Session: oeis-A372313 deep (claude-opus-5-5, informed), 2026-12-25

**Problem:** OEIS A372313 (Ali Sada, Apr 2024). The table has A(n,1) = 2n - 1 and
A(n,k) = A372289(A(n,k-1) + A(n,1)). Conjecture: if A(n,1) ≡ 33 (mod 100), every entry of
row n is ≡ 33 (mod 100).
**Outcome:** solved (check.py PASS on the locked statement), status `promising` -> `solved`.
1 round.

## What I did

1. **Freshness.** The live entry still lists the conjecture with no proof or reference. The
   edit history (https://oeis.org/history?seq=A372313), which the screen session had not opened,
   records two remarks in the 2024 editing discussion. Kevin Ryde (revision #23) said the
   conjecture is true and easy to prove, and that it generalizes to modulus 3(2n-1)+1 in any odd
   row. Thomas Scheuerle (revision #25) sketched the same argument we use. Neither remark is in
   the published entry. A web search and Fried's two arXiv collections of OEIS proofs had nothing
   on A372313. The Fried JIS PDF could not be read as text, so it is unchecked.
2. **Verification.** `python tools/check.py oeis-A372313` printed `PASS: Lean verified -> solved`
   with the existing Proof.lean.
3. **Generalization.** `MathsFactory/OeisA372313/ClaudeGeneral.lean` proves Ryde's version:
   if 4 | M and M | 3(2n-1)+1, every entry of row n is ≡ 2n-1 (mod M). It also proves the odd-row
   corollary (M = 3(2n-1)+1) and re-derives `Claim` as the case M = 100. It built on the first try
   (56 s).
4. Wrote `results/oeis-A372313.md`, which credits the prior informal remarks.

## What I learned

- Check the OEIS edit history (`history?seq=`) during the screen session, not only the live
  page. Editors' discussion comments can already contain a proof sketch that never made it into
  the entry. Here this changes how new the result is: it is formal verification of a claim that
  had been sketched informally.
- The 2-adic valuation lemma for s ≡ 2 (mod 4) (via `Nat.padicValNat_def` and
  `multiplicity_base_mul`) can be reused for any A372289-style step.

## Next step

Nothing more on this problem. The owner may want to decide whether "informally sketched in an
OEIS edit discussion but never published" should count as `solved` or `already-solved` (see
"Questions for the owner" in the claude notes).
