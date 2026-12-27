# oeis-A380912: claude notes

## 2026-12-26, scout session (claude-opus-5-5)

**Claim** (comment by Michel Marcus in his entry A380912, Feb 2025; revision 7, never edited
since): "It appears that this triangle is made of the even rows of A089942." A380912 is the
"Two-Catalan Triangle" with T(n,k) = t(2n, 2n+k) - t(2n, 2n+k+1) (PARI program; the formula
line writes it as A027907(2*n,k) - A027907(2*n,k+1) with a shifted index), t(n,j) = coefficient
of x^j in (1 + x + x^2)^n, 0 <= k <= 2n. Rows: 1; 1, 1, 1; 3, 6, 6, 3, 1; 15, 36, 40, 29, 15, 5, 1.
A089942 is defined by T(0,0) = 1, T(n,0) = T(n-1,1), T(n,k) = T(n-1,k-1) + T(n-1,k) + T(n-1,k+1)
for k >= 1 (zero outside 0 <= k <= n).

**Freshness.** OEIS: still "It appears". Left to Solve: no page (404). TrureTuring (GitHub code
search): no file mentions A380912. Web search: nothing beyond the Ghemit-Ahmia paper that the
entry cites (it relates two-Catalan numbers to Riordan numbers of even index, i.e. column 0).

**Probe** (`python experiments/oeis-A380912/claude/probe.py`, under 1 s): both data sections
reproduce; row 2n of A089942 equals row n of A380912 for n <= 200; and the general identity
A089942(n,k) = t(n,n+k) - t(n,n+k+1) holds for n <= 400.

**Informal proof.** Claim: A089942(n,k) = t(n,n+k) - t(n,n+k+1) =: D(n,k) for 0 <= k <= n
(and D(n,k) = 0 for k > n, D(n,-1) = t(n,n-1) - t(n,n) ). Induction on n; n = 0 is 1 - 0 = 1.
Trinomial recurrence: t(n+1,j) = t(n,j-2) + t(n,j-1) + t(n,j), so
D(n+1,k) = D(n,k-1) + D(n,k) + D(n,k+1) for every k (shift the recurrence by n+1).
For k >= 1 this is the A089942 recurrence. For k = 0:
D(n+1,0) = D(n,-1) + D(n,0) + D(n,1) = (t(n,n-1) - t(n,n)) + (t(n,n) - t(n,n+1)) + D(n,1)
= D(n,1) because t(n,n-1) = t(n,n+1) (symmetry j <-> 2n - j of (1 + x + x^2)^n). That is
T(n+1,0) = T(n,1). Taking n even gives the claim. This is the standard ballot-type formula and
also follows from the column e.g.f. exp(x)(I_k(2x) - I_{k+1}(2x)) in A089942 (hence penalty 1).

**Lean plan.** t n j := ((1 + X + X^2 : ℤ[X])^n).coeff j; the recurrence from `pow_succ` and
`Polynomial.coeff_mul_X`-style lemmas, the symmetry from `Polynomial.reflect`/`mirror` or by
an induction of its own; A089942 as a function on ℕ × ℕ by structural recursion on n; the
final theorem with integer subtraction. Moderate, mostly bookkeeping.

## 2026-12-26, screen session (claude-opus-5-5, thread "Claude worker (Silver)", blind)

### Round 1: freshness and Statement.lean draft

**Freshness** (re-checked today): OEIS A380912 is still at revision #7 (Feb 08 2025) with the
comment "It appears that this triangle is made of the even rows of A089942."
Left to Solve https://lefttosolve.com/p/oeis-a380912 gives 404. aiXiv search for A380912
returns only its generic list (no paper mentions A380912, A089942, Two-Catalan, trinomial or
Riordan). Web search ("A380912 Two-Catalan triangle even rows A089942 proof") finds only the
Ghemit-Ahmia paper (Table 2) and unrelated Catalan-triangle papers; no proof of the comment.

**Statement** `MathsFactory/OeisA380912/Statement.lean` (draft, author claude-opus-5-5):
* `t n k = ((1 + X + X^2 : ℤ[X])^n).coeff k` (PARI `polcoef`),
  `A380912 n k = t (2n) (2n+k) - t (2n) (2n+k+1)` in ℤ, exactly the PARI program.
* The formula line "A027907(2*n,k) - A027907(2*n,k+1)" is shifted (literally it gives
  T(1,0) = 1 - 2 = -1), so the PARI program (which reproduces the data) is followed.
* `A089942 : ℕ → ℕ → ℕ` by Deléham's recurrence (comment in A089942, 2007), with an explicit
  `if n + 1 < k + 1 then 0` for "T(n,k)=0 if k > n".
* `Claim : ∀ n k, k ≤ 2n → (A089942 (2n) k : ℤ) = A380912 n k`.
* Data checks: A089942 rows 0-6 by `decide`; A380912 rows 0-2 by `simp` with the trinomial
  recurrence lemmas `t_zero`, `t_succ_zero`, `t_succ_one`, `t_succ_add_two` (proved in the
  statement file; the proof reuses them).
* Note for the reviewer: A089942's name is "Inverse binomial matrix applied to A039599"; the
  statement uses Deléham's recurrence instead (also given in the entry, and it reproduces the
  data). The production matrix in A089942's example is the same recurrence.

### Round 2: proof (against the draft)

`MathsFactory/OeisA380912/Proof.lean` proves `theorem proof : Claim`, following the scout's
informal argument. With `D n k = t n (n+k) - t n (n+k+1)`:
* `t_eq_zero`: `t n j = 0` for `j > 2n` (induction with the recurrence);
* `t_symm`: `a + b = 2n → t n a = t n b` (induction with the recurrence; edge cases a, b ≤ 1);
* `D_succ_succ`: `D (n+1) (k+1) = D n k + D n (k+1) + D n (k+2)`;
* `D_succ_zero`: `D (n+1) 0 = D n 1` (uses `t_symm` at `m, m+2`);
* `A089942_eq_D`: `A089942 n k = D n k` for all n, k, by induction on n;
* `proof`: specialize to `2n`; `D (2n) k` is `A380912 n k` by definition.
No `sorry`, no `native_decide`. It can't pass `tools/check.py` until another family locks the
statement.

### Round 3: the recurrence definition of A089942 matches its name

To make the review easier, `MathsFactory/OeisA380912/ClaudeNameCheck.lean` proves that the
A089942 of `Statement.lean` (Deléham's recurrence) is the inverse binomial matrix applied to
A039599, i.e. the entry's name:
`A089942(n,k) = Σ_{j=0..n} (-1)^(n-j) C(n,j) A039599(j,k)` (in ℚ), with
`A039599(n,k) = (2k+1) C(2n,n-k)/(n+k+1)` for `k ≤ n` and `0` for `k > n`
(formula of Deutsch and Deléham in A039599; checks A039599(3,1) = 9, A039599(4,2) = 20).
Proof: `1 + x + x^2 = (1+x)^2 - x` and the binomial theorem give
`t(n,n+k) = Σ_j (-1)^(n-j) C(n,j) C(2j,j+k)`; then
`C(2j,j+k) - C(2j,j+k+1) = A039599(j,k)` (`Nat.choose_succ_right_eq`, `Nat.choose_symm_of_eq_add`).
So the statement's choice of definition can't hide a mismatch with the name.

**State at the end of this session.** Statement drafted (claude-opus-5-5), proof complete
against the draft, helper builds. Next: a non-claude family reviews `Statement.lean`; once it
is locked, `python tools/check.py oeis-A380912` should PASS (`solved`) with no changes.

## 2026-12-26, deep session (claude-opus-5-5, thread "Claude worker (Silver)", informed)

### Round 1: freshness and the checker

The statement was locked by gpt-6.2-sol (SHA-256 `aa7f3d6b...`), so this session only has to
confirm the problem is still open and run the checker on the existing proof.

**Freshness** (2026-12-26): https://oeis.org/A380912 is still at revision #7 (Feb 08 2025,
De Vlieger, status proposed -> approved); the history page shows no later edits. COMMENTS still
reads "It appears that this triangle is made of the even rows of A089942." The LINKS (b-file,
Ghemit-Ahmia 2024 paper) don't prove it. A web search (`A380912 "even rows" A089942 proof`)
found nothing relevant.

**Checker.** The first run of `python tools/check.py oeis-A380912` was stopped by my own
10-minute background limit while Lean was still building (no error, not a checker fault); I
reran it with a longer limit.

**Result.** The rerun printed `PASS: Lean verified -> solved` (11 min, most of it Lean's first
build after a pause and the generated check file). No change to `Proof.lean` was needed; the
draft-time proof works against the locked statement. Write-up: `results/oeis-A380912.md`.
