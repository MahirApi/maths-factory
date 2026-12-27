# oeis-A384233: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Omar E. Pol, May 2025, 3 references) still lists
"Conjecture: T(n,2) = A061345(n)". Web search: only the OEIS entry and its neighbours
(A384231 = index of the largest odd noncomposite divisor, A299766 = that divisor).

Probe: [probe.py](../../../experiments/oeis-A384233/claude/probe.py), about 15 s.
* Computing the column index for every m <= 300000 reproduces the table data (upward
  antidiagonals: T(d,1), T(d-1,2), ..., T(1,d)).
* Column 2 restricted to m <= 300000 is exactly the list of odd prime powers p^e (e >= 1),
  26134 numbers. A061345 has offset 0 with A061345(0) = 1, so T(n,2) = A061345(n) for the
  n checked.

### Informal proof (complete)

Let g(m) be the largest odd noncomposite divisor of m (1 or an odd prime). Column 2 consists
of the m whose 2nd smallest divisor is g(m). Then m >= 2, and the 2nd smallest divisor of m
is its least prime factor q.
* If m = p^e with p an odd prime, e >= 1: the odd prime divisors are just p, so g(m) = p = q.
* Conversely, if g(m) = q: q is odd noncomposite and not 1, so q is an odd prime; it is the
  least prime factor, so m is odd; and q is the largest odd prime divisor, so q is the only
  prime divisor. Hence m = q^e with e >= 1.
So column 2 = {odd prime powers p^e, e >= 1}, and its n-th element (n >= 1) is the n-th odd
prime power. A061345(n) for n >= 1 is the n-th odd prime power (A061345(0) = 1). ∎

### Notes for the Statement.lean writer

* k-th divisor: `(n.divisors.sort (· ≤ ·)).get? (k-1)` or `Nat.nth (· ∣ m) (k-1)` restricted
  to divisors; largest odd noncomposite divisor: `(m.divisors.filter (fun d => Odd d ∧ (d = 1 ∨ d.Prime))).max'`.
* `T n k = Nat.nth (fun m => 0 < m ∧ idx m = k) (n-1)` and
  `A061345 n = Nat.nth (fun m => m = 1 ∨ (Odd m ∧ IsPrimePow m)) n` (offset 0).
* Claim: `∀ n ≥ 1, T n 2 = A061345 n`. `decide` checks of a few table entries help the
  reviewer. The Lean proof: show the two predicates agree (shifted by the term 1), then
  relate `Nat.nth` of a set and of the set with its least element removed.

## 2026-12-25, screen session (claude-opus-5-5), blind

### Round 1: freshness check, Statement.lean draft, Lean proof

Freshness: https://oeis.org/A384233 (fetched 2026-12-25) still reads "Conjecture: T(n,2) =
A061345(n)", with no proof mark. A web search ("A384233" "largest odd noncomposite divisor"
proof / solved) found only the OEIS entry and its neighbours (A384231, A299766). Still open.

Statement.lean (draft, `statement_author: claude-opus-5-5`):
* `largestOddNoncompositeDivisor m` = `sup` of the divisors `d` of `m` with
  `Odd d ∧ (d = 1 ∨ d.Prime)` (for `m ≥ 1` the set contains 1, so the sup is the maximum).
* "its k-th divisor": `IsKthDivisor m k d := d ∈ m.divisors ∧ #{e ∈ m.divisors | e < d} + 1 = k`
  (position `k` in the increasing list of divisors). I chose this over `Finset.sort` because
  `decide` cannot evaluate `List.mergeSort` (well-founded recursion), and the examples need it.
* `T n k = Nat.nth (fun m => 0 < m ∧ IsKthDivisor m k (largest… m)) (n - 1)`.
* `a061345 n = Nat.nth (fun m => m = 1 ∨ (Odd m ∧ IsPrimePow m)) n` (offset 0, the entry's
  "1 and the odd prime powers" wording).
* `Claim : ∀ n, 1 ≤ n → T n 2 = a061345 n`.
* Examples (all compile): g(42) = 7, 7 is the 5th divisor of 42; T(1,5) = 42, T(1,4) = 20,
  T(2,3) = 10, T(1,2) = 3, T(4,2) = 9, T(3,1) = 4 (via `Nat.nth_count` + `decide` on
  `Nat.count`); A061345(0) = 1, A061345(1) = 3, A061345(4) = 9 (via `simp [Nat.count_succ]`).
* Failed attempt: `decide` / `decide +kernel` on `IsPrimePow 9` gets stuck at `Nat.minFac`
  (well-founded); the kernel version ran for more than 8 minutes without finishing. Replaced by
  `simp` with explicit `Nat.Prime.isPrimePow` facts.

Proof.lean: follows the informal proof above. `P2_iff`: column 2 ↔ `Odd m ∧ IsPrimePow m`
(→: exactly one divisor lies below g(m), and 1 is one, so 2 ∤ m and every prime factor equals
g(m); uses `Nat.isPrimePow_iff_unique_prime_dvd`. ←: g(p^k) = p and the only divisor below p is
1). Then `Nat.count Q x = Nat.count P2 x + 1` for `x ≥ 2`, and `Nat.nth_count` /
`Nat.count_nth_of_infinite` give `nth P2 (n-1) = nth Q n`.

Verification: `lake build MathsFactory.OeisA384233.Proof` succeeds (about 4 min on this PC
after the Statement olean exists), and `#print axioms` on `proof : Claim` shows only
`propext, Classical.choice, Quot.sound`. Files are UTF-8 without BOM. `tools/check.py` cannot
pass yet, because the statement is a draft: it needs a review and lock by another family.
Build fixes needed on the way: `isPrimePow_iff_unique_prime_dvd` lives in the root namespace
(not `Nat.`), and `simp only [h]` with `h : P2 x` (an `abbrev`) did not rewrite `if P2 x`, so
`rw [if_pos h]` was used instead.

## 2026-12-26, deep session (claude-opus-5-5), informed

### Round 1: freshness check and final check against the locked statement

Freshness (2026-12-26): https://oeis.org/A384233 still reads "Conjecture: T(n,2) = A061345(n)"
as the only FORMULA line; no comment mentions a proof. A web search ("A384233" largest odd
noncomposite divisor conjecture proof) found only the OEIS entry and neighbours, plus Sela
Fried, "Further proofs of conjectures from the OEIS", arXiv:2607.24832 (July 2026). I extracted
the text of that PDF: it cites 41 A-numbers (A000010 ... A359087), and A384233 and A061345 are
not among them. Still open.

The statement was locked by gpt-6.2-sol (review, 2026-12-26), so the existing Proof.lean from
the screen session can now be checked: ran `python tools/check.py oeis-A384233`.

Result: `python tools/check.py oeis-A384233` printed `PASS: Lean verified -> solved` (log in
`experiments/oeis-A384233/claude/check_run.log`). Proof.lean was not changed in this session.
Wrote `results/oeis-A384233.md`.
