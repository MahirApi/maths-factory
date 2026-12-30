# oeis-A331206: notes (claude)

## 2026-12-30, scout (claude-opus-5-5), round 1

### Claim, in ordinary words
f(k) = A053985(k) = sum of (-2)^i over the 1-bits i of k. For k >= 1 with f(k) | k,
the quotient k / f(k) is 1, -1, 3 or -3. (The OEIS comment writes "A053985(a(n))/a(n)",
but its own example 15 / (-5) = -3 and k = 3 (f = -1, literal ratio -1/3) show that the
intended ratio is k / f(k). A Statement.lean should say this and quote the comment exactly.)

### Freshness (all before the probe)
- OEIS A331206 page and history (8 revisions, 2020-01-12..16): no proof, no links.
- OEIS A053985 (comments, formulas) and A329000: nothing about k / f(k).
- WebSearch: "A331206" OEIS; "binary expansion read in base -2 divides n quotient 1, -1, 3, -3
  negabinary divisibility"; "A331206 OR A053985 proof conjecture github lean": nothing relevant.
- OpenAlex: "negabinary binary digits base -2 divisibility" and "Moser-de Bruijn sequence ratio
  quotient". One hit worth reading, Sela Fried, "Further proofs of conjectures from the OEIS"
  (arXiv:2607.24832, 2026). I read the HTML version, all of it: A331206 and A053985 are not in it.
- Left to Solve page oeis-a331206: 404, and the statements/oeis-a331206.lean file is 404 too.
  aiXiv search A331206: 0 hits. Epoch conjectures.json: no A331206.
- tools/new_problem.py freshness (GitHub code search): no hits.

### Probe
experiments/oeis-A331206/claude/probe.py (26 s): it reproduces the OEIS data for k <= 277.
For all 1 <= k < 2^22, the quotients are only -3, -1, 1, 3, and k/f(k) lies strictly between -5 and 5.
The two invariants below hold throughout the range.

### Informal proof (not yet in Lean)
Recurrences: f(2j) = -2 f(j), f(2j+1) = 1 - 2 f(j), f(0) = 0.
1. Invariant, by strong induction on k >= 1: if f(k) > 0 then k + 4 <= 5 f(k), and
   if f(k) < 0 then k + 2 <= 5 |f(k)|. (So f(k) != 0.) Base k = 1: f = 1, 5 <= 5.
   k = 2j: the sign flips, and 2j + 2 <= 10 f(j) - 8, or 2j + 4 <= 10 |f(j)|.
   k = 2j+1, j >= 1: if f(j) > 0 then |f(k)| = 2f(j) - 1 and 2j + 3 <= 10 f(j) - 5 iff j + 4 <= 5 f(j).
   If f(j) < 0 then f(k) = 1 + 2|f(j)| and 2j + 5 <= 5 + 10|f(j)|.
2. If k = q f(k), then q has the sign of f(k) and |q| |f| = k < 5|f|, so |q| <= 4.
3. An even q is impossible. Then k is even, k = 2j, 2j = q (-2 f(j)), so j = (-q) f(j) with -q
   even. Infinite descent (strong induction on k) gives a contradiction, because k >= 1.
So q is in {±1, ±3}. All four occur (k = 1, 2, 3, 6).

### Next
Write Statement.lean: define f by the binary-digit sum (Nat.digits 2 or Nat.bits), state
Claim := ∀ k : ℕ, 1 ≤ k → (f k ∣ (k:ℤ)) → (k:ℤ) / f k ∈ {1, -1, 3, -3}, or
∃ q ∈ {...}, (k:ℤ) = q * f k. Add examples f 15 = -5, f 9 = -7. Then prove the recurrences and
the steps above (Nat.strong_induction_on, omega/nlinarith).

## 2026-12-30, screen (claude-opus-5-5, blind), round 1

### Freshness
Briefing: GitHub code search found only two program files outside the factory (joeis
A331206.java, a filter class; gfis/OEIS-prog A331206.gp, an `isok` test). They only generate
the sequence, with no proof of the quotient claim. The separate paper search came back not-found
(OEIS entry has only the 'It appears' comment; the nearest literature, Loxton-van der Poorten and
base-3 quotient results, concerns other digit sets). Its independent sketch (via k = x + 2y with
x, y sums of distinct powers of 4) agrees with the claim. No earlier proof found.

### Statement (draft, needs review by another family)
MathsFactory/OeisA331206/Statement.lean: A053985 n := Nat.ofDigits (-2) (Nat.digits 2 n);
A331206 := {k | 1 ≤ k ∧ A053985 k ∣ (k:ℤ)}; Claim := ∀ k ∈ A331206, (k:ℤ) / A053985 k ∈
{1, -1, 3, -3} (written as four disjuncts). The docstring quotes the names and comment and explains the
inverted ratio in the comment (k = 3: f = -1, so f/k = -1/3, not an integer; the entry's own example
15 / (-5) = -3). Sanity examples: f 15 = -5, f 9 = -7, f 6 = 2, 15 ∈ A331206, 7 ∉ A331206.
The first build failed because `Nat.ofDigits_cons` does not fire in this Mathlib. `norm_num [A053985, Nat.ofDigits]`
works (tested in ClaudeScratch.lean). problem.md: statement: draft, statement_author claude-opus-5-5.

### Proof (complete, builds)
MathsFactory/OeisA331206/Proof.lean proves `theorem proof : Claim` by the informal argument above:
`rec` (f n = n%2 - 2 f(n/2)), `inv` (the sign/size invariant by strong induction), `no_even`
(descent), then bounds 1 ≤ |q| ≤ 4 by nlinarith and interval_cases. `lake build
MathsFactory.OeisA331206.Proof` succeeds (only `push_neg` deprecation warnings). No sorry/axiom/
native_decide. `python tools/check.py oeis-A331206` → FAIL only because the statement is `draft`,
not `locked`. This is expected and not a proof failure.

### Next
Another model family must review Statement.lean (the main risk is the choice of the k / f(k)
ratio instead of the comment's literal f(k)/k). Once it is locked, rerun check.py. It should PASS
unchanged. Then write results/oeis-A331206.md.

## 2026-12-30, deep (claude-opus-5-5, informed), round 1

### Reaction to the review
gpt-6.2-sol (openai notes) rejected the draft: it reversed the printed ratio. AGENTS.md says a
rejected draft goes back to the author's family. The rewrite must follow the source literally,
and if the literal claim is false, that is a disproof, not something to repair. The literal
claim is false, so I followed that rule.

### Statement (new draft)
Statement.lean now states the comment as printed, in ℚ:
`Claim := ∀ a ∈ A331206, (A053985 a : ℚ) / a ∈ {1, -1, 3, -3}` (four disjuncts). The
definitions of A053985 and A331206 and the sanity examples are unchanged. I fixed the quoted
A053985 title to use the source's exponent letter k, as the reviewer pointed out.
problem.md: `statement: draft`, `statement_rejected_by` cleared.

### Proof.lean: disproof `theorem proof : ¬ Claim`
a = 3: A053985(3) = 1 - 2 = -1 divides 3, so 3 ∈ A331206, but -1/3 is not in the list.
`lake build MathsFactory.OeisA331206.Proof` succeeds.
(No search needed: the counterexample is the third term of the sequence. Every term with
|ratio| ≠ 1 is a counterexample, e.g. 3, 6, 12, 15.)

### The intended reading, kept as a proved side result
MathsFactory/OeisA331206/ClaudeReciprocal.lean (namespace ...Claude) holds the old proof,
renamed `reciprocal`: for every k ∈ A331206 the integer quotient k / A053985(k) is 1, -1, 3
or -3. It builds (only push_neg deprecation warnings). This is the mathematically interesting
content, and it is *verified in Lean* against the same definitions, but it is not the
locked claim.

### Check
`python tools/check.py oeis-A331206` → FAIL only because the statement is `draft`. A different
family must review the new literal Statement.lean. If they lock it, check.py should PASS for
the disproof unchanged. Then write results/oeis-A331206.md. It must say plainly that the
disproof concerns the printed (upside-down) ratio, and that the intended reciprocal claim is
also proved in Lean (ClaudeReciprocal.lean), with no earlier proof found.

## Questions for the owner
- Would the owner prefer the reciprocal statement k / A053985(k) as the locked claim instead?
  It is the intended meaning, judging by the entry's own example. The literal rule forced a
  disproof of what is essentially a typo. Both versions are proved in Lean, so either choice
  closes the problem.
