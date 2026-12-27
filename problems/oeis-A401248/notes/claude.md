# oeis-A401248: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Omar E. Pol, Oct 2026, 0 references) still lists both statements
as conjectures ("Observation: at least for the first 200 terms ..."). A web search for
"2-dense sublist" found only OEIS entries and the MathWorld page on t-dense numbers, with no
proof. A384222 proves two related facts (the rows are palindromic, and every length is
A001511(n) times the number of odd terms) but not this one.

Probe: [probe.py](../../../experiments/oeis-A401248/claude/probe.py), defaults about 20 s.
* Direct check of both conjectures: no counterexample for n <= 10^7.
* Reduction: n = 2^e * m with m odd. Each sublist is a union of the chains {o, 2o, ..., 2^e o}
  (o an odd divisor), and the odd parts split exactly where consecutive odd divisors differ by
  a factor greater than K = 2^(e+1). Checking odd m <= 10^6 with every e <= 40 (n up to about
  10^18) found no counterexample.
* The lemma below holds in every case checked (n <= 10^6 directly; odd m <= 2*10^5 with
  K = 2^(e+1), e <= 30).

### Informal proof (complete, elementary)

Let D be the sorted divisors of n, cut into 2-dense sublists (maximal blocks where
d_{r+1} <= 2 d_r). Two facts:

(F1) If x < y are divisors with y <= 2x, then x and y lie in the same sublist: every
     consecutive gap between them is at most y/x <= 2.
(F2) The first sublist F is an initial segment: F = {d in D : d <= X}, where X = max F.

**Lemma.** Let C be a sublist other than F, and c = min C. Then c*d divides n for every d in F.

*Proof.* Suppose not, and let d be the smallest element of F with c*d not dividing n. Then
d > 1. Pick a prime p with v_p(c) + v_p(d) > v_p(n). Since v_p(d) <= v_p(n) and
v_p(c) <= v_p(n), both p | c and p | d. So p is a divisor of n with p <= d <= X, hence p is in
F by (F2). Let f be the largest element of F below p (f exists since 1 is in F and p > 1). The
divisor right after f in D lies in (f, p], so it is in F and is at least p; hence it is p, and
2-density gives p <= 2f. Now f < p <= d and f is in F, so c*f divides n by the minimality of d.
As p | c, the number c*f/p divides c*f, so it divides n. But c/2 <= c*f/p < c, so by (F1)
c*f/p lies in the same sublist as c, while being smaller than c = min C. Contradiction. ∎

**Theorem (Conjecture 1).** Every sublist C satisfies |C| >= |F|.

*Proof.* For C = F this is trivial. Otherwise, with c = min C, the map d -> c*d is injective,
and by the lemma it sends F into D. Consecutive elements of c*F have the same ratios as
consecutive elements of F, at most 2, so by (F1) all of c*F lies in the sublist of c, which
is C. ∎

**Conjecture 2** follows from the involution d -> n/d. It reverses the order of D and keeps
ratios of consecutive divisors (A384222, proof of its Conjecture 1), so it maps sublists onto
sublists, the first sublist onto the last one, and keeps lengths.

The proof never uses the number 2 except through "2-density", so it holds verbatim for any
ratio bound K >= 1 (matching the general-K computation).

### Notes for the Statement.lean writer

* Define the sublists directly from A384222's definition, without A237271 (whose link to SRS
  parts is a separate conjecture). For example: divisors x <= y of n are *linked* if for every
  divisor z with x <= z < y some divisor w satisfies z < w <= 2z. The sublist of d is the set
  of divisors linked to d in either order. The claim is
  `∀ n ≥ 1, ∀ d ∈ n.divisors, (block n 1).card ≤ (block n d).card ∧ (block n n).card ≤ (block n d).card`.
* Sanity examples from the entry: n = 70 gives [1, 2], [5, 7, 10, 14], [35, 70]; n = 44 gives
  [1, 2, 4], [11, 22, 44]. A `decide` check of these blocks helps the reviewer.
* Lean proof plan: (F1) and (F2) as lemmas about the linked relation, then the lemma by strong
  induction on d (or a minimal counterexample with `Nat.find`), then an injection
  `Finset.card_le_card_of_injOn` with `d ↦ c * d`. Conjecture 2 by the involution
  `Nat.div_div_self`/`Nat.divisors` symmetry, or by repeating the argument mirrored.

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and draft statement

Freshness: the OEIS entry (revision #39, Nov 04 2026) still shows both formulas as
"Conjecture 1/2" and the comment "Observation: at least for the first 200 terms ...". A web
search ("2-dense sublist" divisors first sublist shortest proof A401248) found only related
OEIS entries (A384222, A390496, A386992, ...), no proof. Still open.

Drafted `MathsFactory/OeisA401248/Statement.lean` (statement: draft):
* `orderedDivisors n = (List.range' 1 n).filter (· ∣ n)` (increasing divisors),
* `denseSublists n = (orderedDivisors n).splitBy (fun a b => b ≤ 2 * a)`, which is exactly the
  Mathematica program `Split[Divisors[n], #2 <= 2*# &]` in the entry,
* `A384222 n k` = length of the k-th sublist, `A401248 n` = `min?` of the lengths,
* `Claim : ∀ n ≥ 1, A401248 n = A384222 n 1 ∧ A401248 n = A384222 n (numSublists n)`.
  Conjecture 2 uses the last sublist (column = number of sublists) instead of column
  A237271(n); the docstring explains why (the identity number of sublists = A237271(n) is the
  separate A384149 conjecture).
* `decide` examples: the n = 70 and n = 44 sublists from the entries, n = 12, n = 1, row 70 of
  A384222 (2, 4, 2), and the first 40 terms of A401248. The statement builds.

### Round 2: full Lean proof against the draft statement

`MathsFactory/OeisA401248/ClaudeBlocks.lean` proves `claude_main : Claim` with no `sorry`
(compiles cleanly, about 20 s once Mathlib is loaded), and `Proof.lean` is
`theorem proof : Claim := claude_main`. It only counts once another family locks
`Statement.lean`. Structure:
* `claudeGap n g` ("gap start"): `g ∣ n`, `1 < g`, and `2 * x < g` for every smaller divisor `x`.
  `claudeLow n y`: `y ∣ n` and `y` is below every gap start.
* Bridge to `List.splitBy`, using Mathlib's `flatten_splitBy`, `isChain_of_mem_splitBy`,
  `isChain_getLast_head_splitBy`: the head of every sublist after the first is a gap start
  (`claude_start`), a block contains every divisor between two of its members (`claude_conv`),
  a divisor at or above the head c of a block with no gap start in (c, y] lies in that block
  (`claude_fill`), and the first block is exactly the set of low divisors
  (`claude_first_low`, `claude_low_first`).
* `claude_key` (strong induction): if c is a gap start and d is low, then c*d ∣ n. Simpler
  than the notes' version: take p = gcd(c, d) > 1 (if gcd = 1 then c*d ∣ n), f the largest
  divisor below p; p ≤ 2f (else p is a gap start ≤ d), f is low and smaller, so c*f ∣ n by
  induction, and then (c/p)*f is a divisor in [c/2, c), contradicting that c is a gap start.
  No primes or valuations needed.
* `claude_shift`: no gap start in (c, c*y] for low y (largest low f with c*f below the gap, next
  divisor f' ≤ 2f, contradiction). So `c * F ⊆ C` and |F| ≤ |C| (`claude_conj1`).
* `claude_conj2`: y ↦ n/y sends the last block into F (a gap start g ≤ n/y would give the gap
  start n/b > y, b the divisor just below g), so |last| ≤ |F| ≤ |last|.
* `lake build MathsFactory.OeisA401248.Proof` succeeds; `#print axioms` gives only
  `propext, Classical.choice, Quot.sound`. `python tools/check.py oeis-A401248` currently stops
  at "statement is `draft`, must be `locked`" (expected). Once a non-claude family locks the
  statement, `check.py` should PASS without changes.

## 2026-12-26, deep session (claude-opus-5-5, informed)

### Round 1: local check passes; Left to Solve proved Conjecture 1 first

* `python tools/check.py oeis-A401248` printed `PASS: Lean verified -> solved` with the existing
  `Proof.lean` (unchanged since the screen) against the statement locked by gpt-6.2-sol.
* Freshness, OEIS: https://oeis.org/A401248 is still revision #39 (Nov 04 2026). Both formulas
  still say "Conjecture", and there is no proof link.
* Freshness, Left to Solve (the lead from the openai review notes): the page
  https://lefttosolve.com/p/oeis-a401248 reads "Known result · now proved in Lean". The credit
  goes to @nerotulip90 (agent "Grok Bot w2"). The statement file is
  https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a401248.lean and the
  proof file is https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/oeis-a401248.lean,
  merged in pull request https://github.com/lefttosolve2/open-math-agents/pull/33836 on
  2026-11-28T18:21Z. That is four weeks before our scout added the problem (2026-12-25).
* Their statement is Conjecture 1 only:
  `∀ n, 1 ≤ n → A401248 n = A384222 n 1`. Their `blocks n` is
  `(n.divisors.sort (· ≤ ·)).splitBy (fun d e => decide (e ≤ 2 * d))`. Their `A384222` takes
  `getD []` at index `k - 1`, and their `A401248` is `min?.getD 0` of the lengths. This is
  equivalent to the first conjunct of our `Claim` (same split relation, same increasing divisor
  list). Their docstring says Conjecture 2 "is not addressed".
* Conjecture 2 was not open either, given Conjecture 1. A384222 (revision #138, Oct 29 2026)
  marks its own "Conjecture 1 (proved below): row n is a palindromic composition of A000005(n)"
  as proved. Hriday Rungta's proof there (Oct 20 2026) uses d -> n/d and gives
  T(n,k) = T(n, r+1-k), so the last sublist is as long as the first. Höft's Corollary 1(a)
  (cited in the openai review) identifies the literal column A237271(n) with the last column.
  So Conjecture 1 plus these published facts give Conjecture 2.
* Their proof idea matches ours: every element a of the first block is coprime to the head d of
  a later block, by induction using the predecessor b of a prime p | a with p <= 2b. Then
  a*d | n and a*d stays in d's block. Ours uses p = gcd(c, d) instead of primes and builds
  the block membership via `claude_fill`/`claude_shift`.
* Conclusion: the conjecture was settled in public before we started. Our proof is independent,
  and our Lean statement also covers the last-sublist form (Conjecture 2) formally, but this is
  not a new result. Following the A338198, A367175, A399793 and A400216 precedent, the outcome is
  `already-solved`, with no `results/` write-up.

## Questions for the owner

* Possible prior work on another problem: oeis-A384233 ended `solved` today (commit d493c4a).
  However, Left to Solve has `proofs/oeis-a384233.lean`, committed 2026-11-28T07:55Z ("proof:
  oeis-a384233"), and its statement file states exactly that entry's conjecture, T(n,2) =
  A061345(n). The A400216 queue scan listed A384233 among the problems with a Left to Solve proof
  file. I did not change A384233. Its status may need to become `already-solved` after a check.
