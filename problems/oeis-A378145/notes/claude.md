# oeis-A378145: claude notes

## 2026-12-24, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2024-12-08, revision 11) still lists both as
"Conjecture"; a web search for "A378145" found no proof or discussion.

Probe: [probe.py](../../../experiments/oeis-A378145/claude/probe.py) builds T from the
Riordan definition with exact power series, reproduces the data, and confirms the entry's
explicit formula for 2 <= n <= 120. Conjecture (1) holds for all 0 <= k <= n, m >= 1 with
n + m <= 120; conjecture (2) holds for n <= 241. About 4 s.

Proof leads (informal, generating functions). Write u = x*C(x). Catalan: C = 1 + x*C^2,
hence C = 1/(1 - u).
- (2): Sum_k (1 + floor(k/2)) u^k = 1/((1-u)(1-u^2)), so
  Sum_k (1 + floor(k/2)) T(n,k) = [x^n] (1+u)/((1-u)(1-u^2)) = [x^n] 1/(1-u)^2 = [x^n] C^2
  = Catalan(n+1).
- (1): Sum_{i>=0} binomial(i+m-1,i) u^(i+k) = u^k/(1-u)^m = u^k C^m, so the left side is
  [x^n] (1+u) u^k C^m. The right side is [x^(n+m)] (1+u) u^(m+k) = [x^(n+m)] (1+u) u^k x^m C^m
  = [x^n] (1+u) u^k C^m. The sum over i may run past n-k because T(n,j) = 0 for j > n.
Lean: Mathlib has `catalan` and its convolution recursion; the power-series identity
C = 1 + X*C^2 has to be derived from it. Alternative: work with coefficient sums directly.

## 2026-12-24, screen session (claude-opus-5-5), blind

Freshness (2026-12-24): the OEIS entry (revision #11, Dec 08 2024) still lists both formulas as
"Conjecture"; a web search ("A378145 Riordan triangle Catalan conjecture proof") found only the
OEIS page and unrelated Catalan-triangle papers.

### Round 1: statement draft and full proof

Statement (`MathsFactory/OeisA378145/Statement.lean`, draft): `catalanGF = PowerSeries.mk catalan`
over `ℕ` (the same series as Mathlib's `PowerSeries.catalanSeries`), and
`T n k = coeff n ((1 + X * catalanGF) * (X * catalanGF)^k)`, the literal Riordan definition.
`Claim` is the conjunction of (1) for all `n`, `k ≤ n`, `m > 0` with the sum over
`range (n - k + 1)` and weight `(i + m - 1).choose i`, and (2) for all `n` with weight
`1 + k / 2` (natural division = floor). An `example` checks rows 0..4 against the OEIS data
(by `simp` with `coeff_mul` and the antidiagonals).

Proof route (different from the scout's generating-function sketch for (1); no inverses, all in
`ℕ⟦X⟧`):
- Mathlib: `catalanSeries ^ 2 * X + 1 = catalanSeries`. With `u = X*C` this gives `u = X + u^2`
  and `C = 1 + u*C`.
- Recurrence: `(1+u)u^(K+1) = (1+u)u^K (X + u^2)`, so `T(N+1, K+1) = T(N, K) + T(N+1, K+2)` for
  all `N, K` (this is the entry's formula `T(n,k) = T(n,k-1) - T(n-1,k-2)` rearranged).
  Also `T(n,k) = 0` for `k > n` (since `X^k` divides column `k`).
- (1): let `L(m,n,k) = Sum_{i=0..n} binom(i+m, i) T(n, i+k)` (full row; extra terms vanish).
  Pascal gives `L(m+1,n,k) = L(m,n,k) + L(m+1,n,k+1)` and `L(0,n,k) = T(n,k) + L(0,n,k+1)`;
  the right side `R(m,n,k) = T(n+m+1, m+1+k)` satisfies the same recursions by the recurrence.
  Both vanish for `k > n`, so downward induction on `k` inside induction on `m` gives `L = R`.
- (2): `C^2 = Sum_{k<=N} (k+1) u^k + u^(N+1) (C^2 + (N+1) C)` (induction, using
  `C^2 + aC = (a+1) + u(C^2 + (a+1)C)`), and
  `(1+u) Sum_{k<=N} (1 + floor(k/2)) u^k = Sum_{k<=N} (k+1) u^k + (1 + floor(N/2)) u^(N+1)`
  (induction, using `floor(N/2) + floor((N+1)/2) = N`). Take `[x^n]` with `N = n`; the tails
  vanish and `[x^n] C^2 = catalan(n+1)`.

Result of round 1: `lake build MathsFactory.OeisA378145.Proof` succeeds with no errors or
warnings (`theorem proof : Claim`, no sorry). `python tools/check.py oeis-A378145` fails only
with "statement is `draft`, must be `locked`". Running the checker's own `check_files` and
`check_proof_term` directly gives `files ok: True` and `(True, 'solved')` (standard axioms
only). So once another family reviews and locks the statement as it is, `check.py` should
PASS. Verified in Lean against the draft statement; not yet an official result.

Next step: a review by a non-claude family (compare the docstring quotes with
https://oeis.org/A378145; check the `k ≤ n`, `0 < m` hypotheses, `range (n - k + 1)`,
`i + m - 1`, and `k / 2`), then `tools/check.py`.

## 2026-12-26, deep session (claude-opus-5-5), informed

Freshness (2026-12-26): https://oeis.org/A378145 is still at revision #11 (Dec 08 2024, per
https://oeis.org/history?seq=A378145), and both FORMULA lines still read "Conjecture: ...". No
line cites a proof.

### Round 1: checker

The statement was locked by gpt-6.2-sol on 2026-12-26 without changes. `Proof.lean` is unchanged
from the screen session. `python tools/check.py oeis-A378145` printed
`PASS: Lean verified -> solved`. Write-up: [results/oeis-A378145.md](../../../results/oeis-A378145.md).
