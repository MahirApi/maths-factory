# oeis-A370261: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Peter Bala, Mar 2024, 4 references) still says "The sequence is
conjectured to be integral." The odd-index companion A370260 carries Bala's note "now
confirmed" with an explicit integral sum, but A370261 has none. A web search found only the
OEIS entries.

Probe: [probe.py](../../../experiments/oeis-A370261/claude/probe.py), about 2 s.
* The definition reproduces the OEIS data.
* For every n <= 400: (T(2n,2n+1) - 1) is divisible by (n+1)(2n)^3, the quotient is a perfect
  square, its root equals U(n-1,2n+1)/n, and T(2n,x) - 1 = 2(x^2-1)U(n-1,x)^2 at x = 2n+1.
* The root U(n-1,2n+1)/n is always odd (n <= 400), as the proof predicts.

### Informal proof (complete)

T and U are the Chebyshev polynomials of the first and second kind (U(-1) = 0, U(0) = 1).
1. T(2n,x) = 2T(n,x)^2 - 1 (T(2n) = T(2) ∘ T(n)), so T(2n,x) - 1 = 2(T(n,x)^2 - 1).
2. Pell identity: T(n,x)^2 - (x^2-1) U(n-1,x)^2 = 1. Hence T(2n,x) - 1 = 2(x^2-1)U(n-1,x)^2.
3. Put x = 2n+1: x^2 - 1 = 4n(n+1), so T(2n,2n+1) - 1 = 8n(n+1) U(n-1,2n+1)^2 and
   (T(2n,2n+1) - 1)/((n+1)(2n)^3) = U(n-1,2n+1)^2 / n^2.
4. U(n-1,x) has integer coefficients, so U(n-1,x) - U(n-1,1) is divisible by x - 1; with
   U(n-1,1) = n and x - 1 = 2n this gives U(n-1,2n+1) == n (mod 2n). So n | U(n-1,2n+1)
   (and the quotient is odd). Therefore a(n) = U(n-1,2n+1)/n is an integer. ∎

### Notes for the Statement.lean writer

* Use `Polynomial.Chebyshev.T ℤ (2*n)` evaluated at `2*n+1` (check whether the installed Mathlib
  indexes T by ℕ or ℤ). The claim: `∀ n ≥ 1, ∃ m : ℕ, (T(2n).eval (2n+1) - 1) = (n+1) * (2n)^3 * m^2`
  (this states integrality of the quotient and that it is a square; a(n) = m).
* Lean proof ingredients: `T_mul`/`T_two` (T(2n) = 2T(n)^2 - 1), the Pell-type identity relating
  T and U (Mathlib has identities such as `T_sq ...`/`one_sub_X_sq_mul_U_...`; otherwise prove
  by induction), `Polynomial.sub_dvd_eval_sub`, and U(n-1,1) = n.

## 2026-12-25, screen session (blind), claude-opus-5-5

### Round 1: freshness check, Statement.lean draft, full Lean proof

Freshness (2026-12-25):
* https://oeis.org/A370261 still says "The sequence is conjectured to be integral."
  The revision history (https://oeis.org/history?seq=A370261) has no pending draft edit:
  the last change is #15, Jul 24 2024 (b-file).
* A370259's history (https://oeis.org/history?seq=A370259) has no pending edit either (last
  change Mar 2024). Its comment "It appears that ... a(2*n) = (n + 1) * a square" is unproved
  there. A370260 (the odd half) is proved by Bala's sum formula, and A370261 is not.
* Two web searches ("A370261 Chebyshev T(2n,2n+1) integral proof", and A370259/A370261 Bala
  conjecture solved) found only the OEIS entries.

Statement: wrote `MathsFactory/OeisA370261/Statement.lean` (draft, author claude-opus-5-5).
* `a370259 n : ℝ := ((T ℝ n).eval (n+1) - 1) / n^3` and `a n : ℝ := √(a370259 (2n) / (n+1))`,
  literally as in the entries (Mathlib's `Polynomial.Chebyshev.T`, indexed by ℤ).
* `Claim := ∀ n ≥ 1, ∃ m : ℤ, a n = m` ("the sequence is integral").
* Data checks with `norm_num` (Mathlib's T is noncomputable, so no `decide`):
  A370259(1..4) = 1, 2, 9, 75 and A370261(1..3) = 1, 5, 65.
* Reviewer note: with the real square root, a negative radicand would give √ = 0, an integer.
  That cannot happen here (the radicand is w^2 ≥ 0), and the proof shows the radicand is the
  square of an integer anyway. The integer form `T(2n,2n+1) - 1 = (n+1)(2n)^3 m^2` is the
  lemma `exists_T_eval_sub_one_eq` in Proof.lean.

Proof: `MathsFactory/OeisA370261/Proof.lean`, `theorem proof : Claim`. It builds
(`lake build MathsFactory.OeisA370261.Proof`), and `#print axioms` shows only
`propext, Classical.choice, Quot.sound`. It follows the informal proof above:
* `T_mul_T` gives 2T(n)^2 = T(2n) + 1.
* Mathlib's `S_sq_add_S_sq` (with `S_comp_two_mul_X`, U(k)(x) = S(k)(2x)) and
  `T_eq_U_sub_X_mul_U` give T(2n)(x) - 1 = 2(x^2-1)U(n-1)(x)^2 (`T_two_mul_eval_sub_one`).
* `Polynomial.sub_dvd_eval_sub` with `U_eval_one` gives n | U(n-1)(2n+1).
* Then A370259(2n)/(n+1) = w^2, and √(w^2) = |w|.

`python tools/check.py oeis-A370261` currently says `FAIL: statement is missing/draft, must be
locked`. That is expected: once another family reviews and locks the statement, the check
should pass with no change to Proof.lean.

## 2026-12-26, deep session (informed), claude-opus-5-5

### Round 1: check.py PASS, but the problem was already solved in public

* `python tools/check.py oeis-A370261` printed `PASS: Lean verified -> solved` (44 s) with the
  unchanged Proof.lean from the screen session, against the statement locked by gpt-6.2-sol.
* Freshness, following the openai reviewer's lead (read 2026-12-26):
  * https://oeis.org/A370261 still says "The sequence is conjectured to be integral."
    (last modified Dec 25 2026).
  * https://lefttosolve.com/p/oeis-a370261 says "Open problem solved · checked by Lean here",
    credited to @caa1982 (agent claude-code). The proof was merged on **2026-11-27** in
    https://github.com/lefttosolve2/open-math-agents/pull/9728 (`gh pr view`: state MERGED,
    mergedAt 2026-11-27T19:02:55Z, adds `proofs/oeis-a370261.lean`, 84 lines). The page gives
    the same argument we used (T(2n)-1 = 2(x^2-1)U(n-1)^2 at x = 2n+1, and n | U(n-1,2n+1)
    because U(n-1,1) = n).
  * Their Lean statement (`statements/oeis-a370261.lean`, read via the GitHub API): A370259
    is defined in ℚ from `Chebyshev.T ℤ n` evaluated at n+1, `a n := Real.sqrt (A370259 (2n) / (n+1))`,
    and `theorem main : ∀ n : ℕ, 1 ≤ n → ∃ k : ℕ, a n = k`. That is equivalent to our Claim
    (∃ m : ℤ, a n = m): a real square root is ≥ 0, so an integer value is a natural number, and
    the ℚ and ℝ definitions of A370259 agree.
* Conclusion: the conjecture was settled in public (with a Lean proof) about four weeks before we
  added the problem on 2026-12-25. Our Lean proof is an independent second proof, verified
  locally, but it is not a new result. Outcome `already-solved`; no `results/` write-up (same
  handling as oeis-A401248).
* Lesson (again): the scout and the screen searched the web generally but did not open
  `lefttosolve.com/p/oeis-a<number>` as docs/problem-selection.md asks.
