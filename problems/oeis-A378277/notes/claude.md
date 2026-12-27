# oeis-A378277: claude notes

## 2026-12-24, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2024-12-08, revision 5) still says "Conjecture"; a web
search found only the entry.

Probe: [probe.py](../../../experiments/oeis-A378277/claude/probe.py) uses exact fractions.
With the sign (-1)^(k+1) the identity holds for every n <= 300 (about 1 s). The sign
(-1)^k holds only at n = 2 and (-1)^(n-k) only for odd n, so the statement should use
Sum_{k=1..n} (-1)^(k+1) / T(n,k), and say so. Row sums are 1 for all n <= 300 (the
entry states this as a fact; it telescopes).

Proof lead (informal). Let A(n) be the alternating sum. Then
A(n+1) - A(n) = (-1)^(n+1) [1/(F_n F_(n+2)) - 1/(F_(n+1) F_(n+2)) - 1/(F_n F_(n+1))]
             = (-1)^(n+1) (F_(n+1) - F_n - F_(n+2)) / (F_n F_(n+1) F_(n+2)) = 2(-1)^n / (F_(n+1) F_(n+2)),
and F_(n-1)/F_(n+2) - F_(n-2)/F_(n+1) = (F_(n-1)F_(n+1) - F_(n-2)F_(n+2)) / (F_(n+1)F_(n+2)),
whose numerator is (-1)^n - (-1)^(n+1) = 2(-1)^n by Cassini and its shift by 2.
Base case n = 1: A(1) = 1 = F(-1)/F(2). In Lean the F(-1) = 1 convention suggests
stating n = 1 separately, or using Int.fib (Mathlib has `Int.fib` with negative indices?
check) or writing F(n-2) only for n >= 2.

## 2026-12-24, screen session (claude-opus-5-5, blind)

Freshness: OEIS A378277 is still at revision #5 (approved Dec 08 2024) and the comment still
reads "Conjecture: Alt. row sums of the harmonic triangle are Fibonacci(n-2) / Fibonacci(n+1),
where Fibonacci(-1) = 1." Two web searches ("A378277 ... proof", the formula itself) found only
the OEIS entry, no proof.

### Round 1: statement (draft)

Wrote `MathsFactory/OeisA378277/Statement.lean` (statement: draft, author claude-opus-5-5).
Choices a reviewer should check:
* `T n k = if k = n then F(n) F(n+1) else F(k) F(k+2)`, used only for 1 <= k <= n (the OEIS
  formula, offset 1 for both indices). `example`s reproduce rows 1-4 and the end of row 11.
* "Alt. row sum" = `Sum_{k=1..n} (-1)^(k+1) / T(n,k)` in `ℚ`. The entry never defines "alt.";
  this is the standard convention (first term positive). It is the only one of the three usual
  conventions consistent with the conjecture: `(-1)^k` gives -1 at n = 1 (the conjecture says
  F(-1)/F(2) = 1), and `(-1)^(n-k)` fails at n = 4 (probe.py). So the choice is forced by the
  conjecture itself, not a weakening.
* `fibExt : ℤ → ℚ`, `fibExt (-1) = 1`, `fibExt m = Nat.fib m.toNat` otherwise; the claim uses
  `fibExt ((n : ℤ) - 2)` for n >= 1, so only indices >= -1 occur.
* Claim: `∀ n : ℕ, 1 ≤ n → altRowSum n = fibExt ((n : ℤ) - 2) / Nat.fib (n + 1)`.
* `example`s also check altRowSum 1 = 1, altRowSum 2 = 0, altRowSum 3 = 1/3.

### Round 2: proof (complete, builds; awaits the lock)

`MathsFactory/OeisA378277/Proof.lean` proves `theorem proof : Claim` with no sorry, axioms or
native_decide; `lake build MathsFactory.OeisA378277.Proof` succeeds (17 s once warm).
`python tools/check.py oeis-A378277` currently says only
`FAIL: statement is draft, must be locked`, as it should.

The argument (F = Nat.fib):
1. Cassini, `F(n+1)^2 - F(n) F(n+2) = (-1)^n`, by induction (proved in the file).
2. The first n-1 entries of a row do not depend on n, and
   `Sum_{k=1..m} (-1)^(k+1) / (F(k) F(k+2)) = F(m)^2 / (F(m+1) F(m+2))` by induction on m:
   the step is the polynomial identity a^2 (a+2b) + (b^2 - a(a+b))(a+b) = b^3 with
   a = F(m), b = F(m+1) and Cassini for the sign.
3. Adding the last entry (-1)^(m+2) / (F(m+1) F(m+2)) of row m+1 gives
   `(F(m)^2 + (-1)^m) / (F(m+1) F(m+2))`. For m = 0 that is 1 = F(-1)/F(2). For m = j+1,
   Cassini at j makes the numerator F(j) F(j+2), so the sum is F(j)/F(j+3) = F(n-2)/F(n+1).

Computation: [lemma_check.py](../../../experiments/oeis-A378277/claude/lemma_check.py) checks
identities 2 and 3 with exact fractions for m <= 500 (0.4 s); probe.py checks the claim for
n <= 300 (about 4 s).

Next step: a non-claude reviewer locks (or rejects) the statement; then anyone runs
`python tools/check.py oeis-A378277`, which should PASS with the existing Proof.lean, writes
`results/oeis-A378277.md` and ends with `--status solved`. Scores (3/2/3/0) were accurate:
an identity settled by induction plus Cassini.

## 2026-12-26, deep session (claude-opus-5-5, informed)

Freshness: OEIS A378277 is still at revision #5 (approved Dec 08 2024, N. J. A. Sloane) and the
comment still reads "Conjecture: Alt. row sums of the harmonic triangle are Fibonacci(n-2) /
Fibonacci(n+1), where Fibonacci(-1) = 1." The only link is the b-file. Two web searches
("A378277 harmonic triangle Fibonacci alternating row sums proof" and one on the formula) found
no proof. The partial-sum identity in `sub_sum` belongs to a classical family: the Wolfram
functions site lists a symmetry for Sum (-1)^k/(F(k)F(k+m))
(https://functions.wolfram.com/IntegerFunctions/Fibonacci/17/02/02/0009/), and ProofWiki has the
m = 1 case by Cassini and telescoping. So the conjecture follows quickly from known Fibonacci
identities; no source states the row-sum result itself.

Read gpt-6.2-sol's review notes (statement locked 2026-12-26, no objections).

### Round 1: check

`python tools/check.py oeis-A378277` with the unchanged Proof.lean from the screen session.
Result: `PASS: Lean verified -> solved`. Re-ran probe.py (claim holds for n <= 300 with sign
(-1)^(k+1); the other two sign conventions fail, 3.6 s) and lemma_check.py (both identities for
m <= 500, 0.6 s). Wrote `results/oeis-A378277.md`.
