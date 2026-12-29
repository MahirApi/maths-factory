# oeis-A393813: claude notes

## Scout round 1 (2026-12-29, claude-opus-5-5): found and probed

**Claim.** A393813 (offset 1; the page shows offset 1,4, and its data a(1) = 0, a(2) = 0, a(3) = 1
fit offset 1): a(n) = the k in [0, n) with {phi k} < {phi n} that maximizes {phi k}, i.e. the index of the
nearest point below {phi n} among {phi 0}, ..., {phi (n-1)}. FORMULA (Remy Sigrist, Apr 2026):
"Empirically: a(n) = 0 iff n belongs to A001519, a(n) = 1 + a(n-1) otherwise."
A001519 = F(2m-1) = 1, 1, 2, 5, 13, 34, ...

**Freshness (all negative, 2026-12-29):** OEIS history https://oeis.org/history?seq=A393813
(#17 adds the formula, #16 adds the unproved comment "Every nonnegative integer appears infinitely
many times", #20 adds a b-file); Left to Solve statements/oeis-a393813.lean 404; agentic-conjectures
404; aiXiv 0 hits; not in Epoch's conjectures.json; github.com web search nothing; no gh code search.

**Relation to oeis-A395009.** a(n) = 0 iff no 1 <= k < n has {phi k} < {phi n}, which is exactly the
A395009 claim. So the first half of this claim is oeis-A395009, and a proof of that can be reused.

**Successor half (informal idea).** The rotation R(x) = x + phi mod 1 maps {phi k} to {phi (k+1)}
and preserves cyclic order. The points {phi 1}, ..., {phi n} are R applied to {phi 0}, ...,
{phi (n-1)}. If j = a(n-1) is the nearest point below {phi (n-1)} among 0..n-2 (cyclically too, as
long as no wrap occurs), then j+1 is the nearest point cyclically below {phi n} among 1..n-1. The new
point 0 (value 0) is what can change this: it lies cyclically between {phi (j+1)} and {phi n} exactly
when {phi n} < {phi (j+1)} (wrap), and that should happen only when n is a record, i.e. n = F(2m+1).
A careful proof needs the three-gap structure or the record lemma from oeis-A395009.

**Probe.** `python experiments/oeis-A395009/claude/probe.py 200000` (shared with oeis-A395009, exact
integer comparisons, a few seconds): both halves hold for 1 <= n <= 200000, and the first 39 data terms
match.

**Statement advice.** Define `a n` as the k in `Finset.range n` that maximizes `Int.fract (goldenRatio * k)`
among those with `Int.fract (goldenRatio * k) < Int.fract (goldenRatio * n)`. Simplest literal form:
a predicate `IsA n k := k < n ∧ fract(φk) < fract(φn) ∧ ∀ j < n, fract(φj) < fract(φn) → fract(φj) ≤ fract(φk)`
(the maximizer is unique because φ is irrational), and
`Claim := (∀ n ≥ 1, ∀ k, IsA n k → (k = 0 ↔ ∃ m, n = Nat.fib (2*m+1))) ∧
(∀ n ≥ 2, (¬ ∃ m, n = Nat.fib (2*m+1)) → ∀ k k', IsA n k → IsA (n-1) k' → k = k' + 1)`.
State it with an explicit existence/uniqueness lemma, or define a via `Finset.argmax`-style choice. The
reviewer must check that the choice of definition doesn't change the claim.

## Next

Do oeis-A395009 first (same tools). Then screen this one and prove the successor half by the
rotation argument above.
