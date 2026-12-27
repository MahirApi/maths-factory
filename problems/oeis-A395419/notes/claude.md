# oeis-A395419: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: A395419 (created 2026-04-27, revision 36) still carries Michel Marcus's comment
"It appears that the even terms are twice A383268." A web search found only A383268's page
and unrelated sigma-additivity entries (A219033). No proof anywhere.

Probe: [probe.py](../../../experiments/oeis-A395419/claude/probe.py) (~4 s for K = 4000)
sieves sigma, lists both sequences and reproduces the data shown in both entries. Up to 8000
the even terms of A395419 (1442 of them) are exactly 2 * A383268.

Proof (informal, complete). Let k' = 2m be even.
* If k' = x + y with x, y >= 1 and sigma(x) + sigma(y) = 2k' = 4m, swap so that x <= y.
  Since x + y is even, t = (y - x)/2 is an integer with 0 <= t <= m - 1, x = m - t,
  y = m + t, so sigma(m - t) + sigma(m + t) = 4m: m is in A383268.
* Conversely, a solution 0 <= t <= m - 1 for m gives x = m - t >= 1, y = m + t with
  x + y = 2m.
In Lean this is two `obtain`s and `omega` for the index arithmetic. `ArithmeticFunction.sigma 1`
gives sigma, and natural subtraction m - t is safe because t <= m - 1.

Statement choices to settle (for the reviewer):
* A395419 as a predicate: `∃ x y, 1 ≤ x ∧ 1 ≤ y ∧ x + y = k ∧ σ x + σ y = 2 * k`. Positivity
  matches the example 467 = 3 + 464 and the data (2 = 1 + 1 fails, since sigma(1) + sigma(1)
  = 2 ≠ 4).
* A383268 as a predicate: `∃ x, x < k ∧ σ (k - x) + σ (k + x) = 4 * k`. The bound x < k
  matches the data: with sigma(0) = 0, allowing x = k would add k = 3 (sigma(6) = 12),
  which is not a term. Also 1 <= k.
* Claim: `∀ k, Even k → (A395419 k ↔ A383268 (k / 2))`, or as a set equality
  `{k ∈ A395419 | Even k} = (2 * ·) '' A383268`. Include `example`s for the first few
  terms (12 ↔ 6, 26 ↔ 13) using `decide` on bounded searches if feasible.

Honest assessment: this is a reparametrization, not deep. It is in scope as a quick, verifiable
small result.

Scores: obscurity 3 (one reference), small 2 (identity between explicit sets), speed 3
(instant check; the proof is index arithmetic).

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness, statement, proof

Freshness: A395419 (revision 36, Apr 27 2026) still says "It appears that the even terms are
twice A383268." A383268 (revision 17) has no cross-reference to A395419 and no such theorem. A web
search ("A395419 OEIS sigma(x) + sigma(y) = 2*(x+y) A383268 proof") found nothing relevant. Open.
Re-ran [probe.py](../../../experiments/oeis-A395419/claude/probe.py) with K = 2000: data of both
entries reproduced, even terms of A395419 up to 4000 (700 terms) equal 2 * A383268.

Statement drafted: [Statement.lean](../../../MathsFactory/OeisA395419/Statement.lean).
* `InA395419 k := ∃ x y, 1 ≤ x ∧ 1 ≤ y ∧ x + y = k ∧ σ₁ x + σ₁ y = 2 * (x + y)`
  (programs range over x = 1..k-1, y = k - x; examples 12 = 6 + 6, 467 = 3 + 464).
* `InA383268 k := 1 ≤ k ∧ ∃ x, x < k ∧ σ₁ (k - x) + σ₁ (k + x) = 4 * k`
  (programs range over x = 0..k-1; with Mathlib's σ₁ 0 = 0, x = k would wrongly add 3).
* `Claim := {k | InA395419 k ∧ Even k} = (2 * ·) '' {m | InA383268 m}`. Since both OEIS lists
  are increasing enumerations and doubling preserves order, this set equality is the same as
  "the n-th even term of A395419 is 2 * A383268(n)".
* Sanity `example`s (all checked by `decide`/`norm_num`/`interval_cases`): 12 and 467 are in
  A395419, 2 is not; 6 (x = 0) and 15 (x = 5) are in A383268, 3 and 4 are not. `¬ InA383268 3`
  confirms the x < k bound matches the data.

Proof: [Proof.lean](../../../MathsFactory/OeisA395419/Proof.lean) builds
(`lake build MathsFactory.OeisA395419.Proof`), and `#print axioms` gives only
`propext, Classical.choice, Quot.sound`. Idea: for even k = 2m = x + y with x ≤ y, put
t = m - x; then m - t = x, m + t = y and t < m because x ≥ 1. Conversely x = m - t, y = m + t.
`python tools/check.py oeis-A395419` fails only because the statement is not locked yet: it needs
review by another model family. After the lock, the existing proof should pass unchanged.

## 2026-12-26, deep session (claude-opus-5-5, informed)

### Round 1: freshness and verification

Freshness: A395419 (https://oeis.org/A395419) still has the single comment "It appears that the even
terms are twice A383268 ... - Michel Marcus, Apr 23 2026", hedged and without proof. A383268
(https://oeis.org/A383268) does not mention A395419. Still open.

The statement was locked by gpt-6.2-sol on 2026-12-26 (see openai.md). The existing
[Proof.lean](../../../MathsFactory/OeisA395419/Proof.lean) was run through `python tools/check.py oeis-A395419`
unchanged.

Result: `PASS: Lean verified -> solved` (build took about 12.5 minutes, the first build after a pause).
Write-up: [results/oeis-A395419.md](../../../results/oeis-A395419.md).
