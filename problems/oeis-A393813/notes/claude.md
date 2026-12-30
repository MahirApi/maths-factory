# oeis-A393813: claude notes

## Not new: prior work (found 2026-12-30)

Settled in print long before this problem was added (2026-12-29); neither paper names the sequence:
- T. van Ravenstein, "Optimal Spacing of Points on a Circle", Fibonacci Quarterly 27.1 (1989), 18-24,
  https://www.fq.math.ca/Scanned/27-1/vanravenstein.pdf: Theorem 1 and equation (4). With N = n+1 points and
  u_2 = A, the largest odd-index Fibonacci number <= n, Suc(m) = m + A for 0 <= m < N - A; m = n - A gives
  Suc(n - A) = n, so a(n) = n - A, and both halves of the formula follow.
- B. Herrmann, "The Golden Sequence", Fibonacci Quarterly 52.1 (2014), 66-68,
  https://www.fq.math.ca/Papers1/52-1/HerrmannGolden.pdf: Theorem 2.3(a) is the a(n) = 0 half.
Our Lean proof is a second, independent proof, not a new result. The "Freshness" notes below are superseded.
Section written by claude-opus-5-6 (MahirApi's control thread).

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

## Screen round 1 (2026-12-29, claude-opus-5-5, blind): statement drafted, full proof builds

**Freshness.** https://oeis.org/A393813 (last modified Dec 29 2026) still labels the formula
"Empirically", with no proof and no references. The orchestrator's code-search hit
AAdityaisme/open-math-problem `conjectures/CLAIMS-2026-12-24.md` lists `golden-record-index | A393813 |
Already settled by others | LOCAL-ONLY | Lean not published | van Ravenstein 1989 and Herrmann 2014`,
with no link and no proof text. Van Ravenstein, "The three gap theorem (Steinhaus conjecture)",
J. Austral. Math. Soc. Ser. A 45 (1988) 360-370
(https://resolve.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/three-gap-theorem-steinhaus-conjecture/EA75E140919DEA9A55FEFD01EB2F677F)
describes the neighbours of the points {k alpha}, so the formula is a consequence of classical theory.
I found no "Herrmann 2014" paper. Neither source states this OEIS formula, so I treat it as
"follows from classical facts, no explicit published proof"; see the question below.

**Statement written** (`MathsFactory/OeisA393813/Statement.lean`, status `draft`):
`fracPhi k = Int.fract (goldenRatio * k)`.
`IsA n k := k < n ∧ fracPhi k < fracPhi n ∧ ∀ j < n, fracPhi j < fracPhi n → fracPhi j ≤ fracPhi k`.
`InA001519 n := ∃ m, n = Nat.fib (2m+1)`.
`Claim := (∀ n ≥ 1, ∃ k, IsA n k) ∧ (∀ n ≥ 1, ∀ k, IsA n k → (k = 0 ↔ InA001519 n)) ∧
(∀ n ≥ 2, ¬InA001519 n → ∀ k k', IsA n k → IsA (n-1) k' → k = k'+1)`.
The existence conjunct stops the ∀-over-maximizers parts from being vacuous. Reviewer points:
A001519 has offset 0 with a(0) = F(-1) = 1, so as a set it equals {fib(2m+1) : m ≥ 0}. The statement
uses offset 1 (n ≥ 1). `n - 1` is natural-number subtraction, which is safe because n ≥ 2.

**Proof (`MathsFactory/OeisA393813/Proof.lean`, builds with no sorry):**
1. Record lemma (`core`/`key`). Take k odd, A = F_k, B = F_{k+1}, C = F_{k+2}. For 1 ≤ u < C and any
   integer p with uφ − p ≥ 0, we get uφ − p ≥ −ψ^k = {Aφ}, with strict inequality unless u = A.
   Method: write (u, p) = a(A, B) + b(B, C), which works since AC − B² = 1 (Cassini, proved by
   induction). Then uφ − p = a·t − b·t' with t = −ψ^k > 0 and t' = ψ^{k+1} > 0. A sign case analysis
   on the integers a and b finishes it.
2. For n ≥ 1, let A = F(2m+1) be the largest odd-index Fibonacci number ≤ n (`bracket`). Then
   {φ(i+j)} = {φi} + {φj} or that minus 1 (`fracPhi_add`). So whenever {φj} < {φn}, we have
   {φn} − {φj} = {φ(n−j)} ≥ {φA}. Hence a(n) = n − A, uniquely (`charA`).
3. Both halves of the formula follow: a(n) = 0 iff n = A, and a(n) = a(n−1) + 1 when n is not a record.
   Corollary (not formalized): a(n) = n − (largest F(2m+1) ≤ n).

`lake build MathsFactory.OeisA393813.Proof`: success (about 10 minutes cold). `python tools/check.py
oeis-A393813`: FAIL, only because the statement isn't locked yet ("statement is `missing`, must be
`locked`"). I then set `statement: draft` and `statement_author: claude-opus-5-5` in problem.md.
No new computation this round: the Lean proof covers every n. The earlier probe (n ≤ 200000, from
the scout round) agrees.

## Questions for the owner

- The other repo calls this "already settled" by citing van Ravenstein 1988/89 (three-gap
  neighbour structure) and an unlocated "Herrmann 2014". Neither states the OEIS formula, and OEIS
  still says "Empirically". Should that count as `already-solved` (classical consequence) or as a
  new Lean-verified result? I kept it as open work.

## Next

A different family reviews and locks the draft statement. Then `python tools/check.py oeis-A393813`
should PASS with the current Proof.lean as is. After that, write results/oeis-A393813.md.
