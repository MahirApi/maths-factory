# oeis-A372313: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Ali Sada, created May 2024, 0 references) has the conjecture as
its only comment, with no later "proved" note. A web search for the A-number and the
conjecture found nothing.

Probe: [probe.py](../../../experiments/oeis-A372313/claude/probe.py), about 1 s.
* The definition reproduces the OEIS data. The table is read as A(1,1); A(1,2), A(2,1);
  A(1,3), A(2,2), A(3,1); ... (that is, antidiagonal d lists A(1,d), ..., A(d,1)).
* Rows with A(n,1) = 2n - 1 == 33 (mod 100), i.e. n == 17 (mod 50): all 1000 rows with
  n <= 50000, columns k <= 200, are == 33 (mod 100). No counterexample.

### Informal proof (complete)

Write f = A372289, f(m) = m*2^e + (4^e - 1)/3 with e = v_2(m), and c = A(n,1) = 2n - 1.
Assume c == 33 (mod 100). Induction on k: A(n,1) = c == 33. If A(n,k) == 33 (mod 100), then
s = A(n,k) + c == 66 (mod 100). Since 4 | 100, s == 66 == 2 (mod 4), so e = v_2(s) = 1 and
f(s) = 2s + (4 - 1)/3 = 2s + 1 == 133 == 33 (mod 100). So A(n,k+1) == 33 (mod 100). ∎

Side remark: the same argument shows 33 is the only residue r mod 100 for which "x == c == r
implies f(x + c) == r" holds via e = 1 (it needs r odd and 3r + 1 == 0 mod 100).

### Notes for the Statement.lean writer

* `f m = m * 2^(padicValNat 2 m) + (4^(padicValNat 2 m) - 1) / 3` (natural division is
  exact here). Define the row by recursion on k: `A n 1 = 2n - 1`, `A n (k+1) = f (A n k + A n 1)`
  for k >= 1 (or index from 0 and shift, with `decide` checks of the data terms).
* Claim: `∀ n ≥ 1, (2*n - 1) % 100 = 33 → ∀ k ≥ 1, A n k % 100 = 33`.
* Lean proof: induction on k; the key fact `padicValNat 2 s = 1` for `s % 4 = 2`.

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness, statement, proof

Freshness:
* OEIS A372313 (Ali Sada, Apr 26 2024, last edited May 31 2024): the conjecture is still a bare
  "Conjecture:" comment, with no proof, reference or "proved" note.
  https://oeis.org/A372313. A372289's definition: https://oeis.org/A372289.
* A web search for the A-number and for the conjecture found nothing.
* Not in the "OEIS Open" benchmark (arXiv:2608.11941): neither 372313 nor 372289 appears in its
  conjecture list
  https://raw.githubusercontent.com/epoch-research/LeanOpenProblems-results/main/metadata/oeis/conjectures.json
  (searched with grep).
* No formal-conjectures upstream. The problem is still open.

Probe: [probe.py](../../../experiments/oeis-A372313/claude/probe.py) re-run (0.2 s). The OEIS
data matches, and there is no counterexample in rows n == 17 (mod 50), n <= 50000, columns k <= 200.

Statement ([Statement.lean](../../../MathsFactory/OeisA372313/Statement.lean), status `draft`):
* `a372289 m = m * 2 ^ padicValNat 2 m + (4 ^ padicValNat 2 m - 1) / 3`.
* `A n : ℕ → ℕ` with `A n 0 = 0` (junk), `A n 1 = 2 * n - 1`, and
  `A n (k + 2) = a372289 (A n (k + 1) + (2 * n - 1))`. `A n 1` is written out so that the
  recursion is structural.
* `Claim : ∀ n, 1 ≤ n → A n 1 ≡ 33 [MOD 100] → ∀ k, 1 ≤ k → A n k ≡ 33 [MOD 100]`.
* `example` checks, all by `decide +kernel`: A372289's first 16 terms, all 55 data terms of
  A372313 read by antidiagonals (A(1,d), A(2,d-1), ..., A(d,1)), and rows 3 and 6 (columns
  1 to 8) of the table in the EXAMPLE section. Plain `decide` cannot evaluate `padicValNat`
  (its `maxPowDvdDiv.go` is well-founded recursion), but `decide +kernel` can. The checker allows
  it: it uses only kernel reduction and standard axioms.

Proof ([Proof.lean](../../../MathsFactory/OeisA372313/Proof.lean)), complete. It builds, and
`#print axioms` shows only propext, Classical.choice and Quot.sound:
* `padicValNat_two_of_mod_four`: `s % 4 = 2 → padicValNat 2 s = 1`. Write s = 2t with t odd,
  then `Nat.padicValNat_def` and `multiplicity_base_mul`.
* `a372289_of_mod_four`: `s % 4 = 2 → a372289 s = 2 * s + 1`.
* `row_mod`: induction on k, with `omega` for the residues mod 4 and mod 100.
* `tools/check.py oeis-A372313` currently fails only with "statement is `missing`, must be
  `locked`". The statement is now a claude draft and needs a review from another family.

Lean API note (this Mathlib, v4.38.0-rc2): the old `padicValNat_*` lemma names are deprecated
aliases of `multiplicity_*` lemmas. The bridge is `Nat.padicValNat_def :
padicValNat p n = multiplicity p n` (in namespace `Nat`).

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness, verification, generalization

Freshness (today):
* Live entry https://oeis.org/A372313: the only COMMENTS line still reads "Conjecture: if A(n,1)
  is congruent to 33 (mod 100), then all terms on the n-th row are congruent to 33 (mod 100)."
  It has no REFERENCES section and one link (the b-file). Status approved. The last revision is #27
  (N. J. A. Sloane, 2024-05-31).
* **Prior informal argument found in the edit history** (https://oeis.org/history?seq=A372313,
  which I had not checked in the screen session). It is part of the editing discussion and was
  never added to the entry:
  * Kevin Ryde, revision #23 (2024-05-06): "your conjecture is true and you'll be able to prove
    it from the definitions without difficulty", and "I think (now!) that it holds in any odd n row
    (modulus M = 3*(2n-1)+1)", so "100" is not special.
  * Thomas Scheuerle, revision #25 (2024-05-08), sketched our argument: e = valuation(2*A(n,1))
    = 1, a number ending in 33 plus another gives one ending in 66, and the next term ends in 33
    again.
  So the truth of the conjecture, with a proof sketch, was noted informally by OEIS editors in
  2024. The published entry still calls it a conjecture, and no proof has been published anywhere.
* Web search ("A372313 OEIS conjecture 33 mod 100 proof"): nothing about this sequence. Fried,
  "Proofs of some Conjectures from the OEIS" (https://arxiv.org/html/2410.07237v3) and "Further
  proofs of conjectures from the OEIS" (https://arxiv.org/html/2607.24832; its table of contents
  lists other A-numbers) don't treat A372313. The Fried JIS vol. 29 PDF
  (https://cs.uwaterloo.ca/journals/JIS/VOL29/Fried/fried21.pdf) could not be read as text, so
  that one is unchecked.

Verification: `python tools/check.py oeis-A372313` printed `PASS: Lean verified -> solved`
against the locked statement (sha256 e05dd9d0...).

Generalization (Ryde's remark), **verified in Lean**:
[ClaudeGeneral.lean](../../../MathsFactory/OeisA372313/ClaudeGeneral.lean) builds.
* `claude_row_mod_general`: if `4 ∣ M` and `M ∣ 3(2n-1)+1`, then `A n k ≡ 2n-1 [MOD M]` for
  all k ≥ 1.
* `claude_odd_row`: for odd n, every term of row n is `≡ 2n-1 (mod 3(2n-1)+1)`.
* `claude_claim_via_general`: the locked `Claim` again, as the case M = 100.

## Questions for the owner

* The conjecture is proved in Lean, and the OEIS entry still lists it as open. However, two OEIS
  editors said in the 2024 edit discussion that it is true, and one sketched this same
  argument. I recorded the session as `solved` because there is no published proof and
  the entry still says "Conjecture". Should results like this, where the argument was known
  informally but never published, count as `solved` or as `already-solved`?
