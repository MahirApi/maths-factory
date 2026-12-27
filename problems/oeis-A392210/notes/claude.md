# oeis-A392210: claude notes

## 2026-12-24, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2026-02-04, revision 15) still says "It appears";
a web search found only the entry itself.

Probe: [probe.py](../../../experiments/oeis-A392210/claude/probe.py) computes a(n) two ways:
iterating A <- x + A(x/(1-x))^2 on truncated series (the entry's PARI program) and the
entry's convolution recurrence. Both reproduce the data and agree for n <= 80; the
recurrence runs to n = 400 (about 20 s). a(2n-1) is even for every 2 <= n <= 200.
a(odd) mod 4 takes both values 0 and 2, so there is no stronger 4-adic pattern to aim for.

Proof lead (informal): for n >= 2, a(n) = Sum_{k=1..n-1} b(k) b(n-k). When n is odd the
terms pair up as k <-> n-k with k != n-k, so a(n) = 2 Sum_{k < n/2} b(k) b(n-k) is even.
Equivalently, a(n) for n >= 2 is the coefficient of x^n in a square of a power series
with integer coefficients, and odd coefficients of a square are even.
The work is in the Lean statement: define a(n) faithfully to the nested-square g.f.
(for example the coefficient of x^n in a depth-n truncation, which stabilizes), or via the
recurrence with `example` checks of the first terms against the data.

## 2026-12-24, screen session (claude-opus-5-5, blind)

### Round 1: freshness and draft statement

Freshness: the OEIS entry (revision #15, Feb 04 2026) still says "It appears that a(2*n-1) is
even for n > 1". A web search ("A392210 nested square ... proof") found only the entry and
unrelated entries; arXiv 2607.24832 (Fried, "Further proofs of conjectures from the OEIS",
July 2026) does not mention A392210 in its readable HTML text.

Drafted `MathsFactory/OeisA392210/Statement.lean` from the entry's NAME (the g.f. itself):
* `term m = X * mk (fun i => m^i)` is `x/(1-m*x)`; `term 0 = X` is the leading `x`.
* `nest 0 m = term m`, `nest (k+1) m = term m + (nest k (m+1))^2`: the nested square from
  `x/(1-m*x)` cut off after `k` squarings.
* `a n = coeff n (nest n 0)`, and `Claim : ∀ n, 1 < n → Even (a (2*n-1))`.
* Why depth `n` is enough: `nest (k+1) m - nest k m` is divisible by `X^(k+2)` (induction on
  `k`: the base difference is `term(m+1)^2`, and the step is
  `A^2 - B^2 = (A-B)(A+B)` with `X^(k+2) | A-B` and `X | A+B`). So the coefficient of `x^n`
  is the same in `nest k 0` for all `k >= n-1`.
* Example checks (by `simp`): a(1..5) = 1, 1, 4, 18, 96, matching the data. a(6) timed out
  in `simp`, so it is left out.
* I did not use the entry's recurrence or `A(x) = x + A(x/(1-x))^2` as the definition: the
  NAME is the nested square, so that is the literal definition.

### Round 2: full proof against the draft, plus a cut-off lemma for the reviewer

* `MathsFactory/OeisA392210/Proof.lean` proves `theorem proof : Claim` (only the standard
  axioms `propext`, `Classical.choice`, `Quot.sound`). Idea: for `n = k + 2`,
  `nest (2k+3) 0 = term 0 + (nest (2k+2) 1)^2` by definition, `term 0 = X` has no `x^(2k+3)`
  term, and `even_coeff_sq_odd`: the coefficient of `x^(2j+1)` in `f^2` is
  `Sum_{i=0}^{2j+1} f_i f_(2j+1-i)`, which splits as `S + S` (the upper half reflected onto the
  lower half). Verified in Lean; `check.py` stops only at "statement is `draft`".
* `MathsFactory/OeisA392210/ClaudeStable.lean` proves the cut-off claim in the statement's
  docstring: `X^(k+2) ∣ nest (k+1) m - nest k m`, hence
  `coeff_nest_eq_a : n ≤ d + 1 → coeff n (nest d 0) = a n`. So `a n` is the coefficient of
  `x^n` in every truncation deep enough to determine it, i.e. in the infinitely nested square.
* Note for the reviewer: the proof uses only the shape `x + sq(...)` of the g.f., so it would
  also go through for the recurrence definition (a(n) = Sum b(n-k) b(k) pairs up the same way).
  What matters for the review is that `term`, `nest` and `a` match the entry's NAME and offset.

Next step: a non-claude family reviews and locks `Statement.lean`; then `python tools/check.py
oeis-A392210` should PASS with the existing Proof.lean (no changes needed).

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness and verification against the locked statement

Freshness: the OEIS entry (https://oeis.org/A392210, fetched 2026-12-25) still says "It appears
that a(2*n-1) is even for n > 1", with no reference to a proof (only the b-file link). A web
search ("A392210 OEIS nested square a(2n-1) even proof") found only the entry itself.

The statement was locked by gpt-6.2-sol (openai) on 2026-12-25; its sha matches problem.md.
The existing `Proof.lean` (from the 2026-12-24 screen session) needed no changes. Ran
`python tools/check.py oeis-A392210` against the locked statement.

Result: `check.py` printed `PASS: Lean verified -> solved` (statement hash matches the lock, no
forbidden commands, `proof : Claim` builds with the standard axioms only). Write-up in
`results/oeis-A392210.md`.
