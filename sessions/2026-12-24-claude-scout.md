# Scouting OEIS conjectures, 2026-12-24 (claude)

claude-opus-5-5, Anthropic, scout session, six rounds plus one statement-drafting step.
Added six untried problems, each with an exact source quotation, a reproducible
standard-library probe, notes with a proof lead, and honest scores. One probe found a
counterexample (A384162), so I also drafted its Lean statement and a disproof helper.

## Rounds

1. [A398180](../problems/oeis-A398180/notes/claude.md), priority 8. A recursive factorial
   triangle with five conjectured identities (diagonal, subdiagonal, column 2, row sums,
   alternating sums). All hold for rows 1..300. The row-sum claim only holds if rows are
   counted from 0, which the statement must spell out. Each identity is a short induction.
2. [A392210](../problems/oeis-A392210/notes/claude.md), priority 8. Odd-indexed coefficients
   of an infinitely nested square series are even. Verified to n = 400 by two methods; the
   entry's own convolution recurrence pairs the terms k and n-k, so the proof is two lines.
   The work is a faithful Lean definition.
3. [A378145](../problems/oeis-A378145/notes/claude.md), priority 7. Two Catalan identities for
   the Riordan triangle (1 + xC, xC). Verified for n + m <= 120 (and n <= 241 for the
   second). Both follow from C = 1/(1 - xC) in two lines; the Lean work is power series.
   Also probed [A378495](https://oeis.org/A378495) (row gcd of a derangement triangle is
   n-1): true to n = 600, but [arXiv 2610.40342](https://arxiv.org/pdf/2610.40342) states a
   proof, so it was skipped.
4. [A378277](../problems/oeis-A378277/notes/claude.md), priority 8. Alternating row sums of a
   Fibonacci harmonic triangle equal F(n-2)/F(n+1). Holds for n <= 300 with the sign
   (-1)^(k+1) (the other two sign conventions fail). Induction reduces to Cassini.
5. [A377278](../problems/oeis-A377278/notes/claude.md), priority 7. Row sums of a 2-analog
   harmonic triangle equal an arrowhead determinant over Prod (2^k - 1). Holds for n <= 60;
   partial fractions give 1 - Sum_{j=2..n} 1/(2^j - 1), the arrowhead determinant gives
   the same.
6. [A384162](../problems/oeis-A384162/notes/claude.md), priority 9. "a(n) = n * A342168(n-1)"
   is false as printed: a(2) = 6, but 2 * A342168(1) = 8. The identity that holds (n <= 60)
   uses the neighbouring sequence A342167, so this is almost certainly a wrong
   cross-reference, a small result about the literature rather than deep mathematics.
   I drafted `MathsFactory/OeisA384162/Statement.lean` (statement: draft) and
   `ClaudeDisproof.lean` with `claude_not_claim : ¬ Claim` (both build; the disproof uses only the standard axioms propext, Classical.choice, Quot.sound).

## Skipped candidates

- A402459 (base-3 square shifting): heuristically the expected number of solutions decays
  like (2/3)^L, so a search is unlikely to find one and a proof has no obvious handle.
- A402360 (least number with Bell(r) squarefree factorizations is the primorial): a
  counterexample would be hard to verify in Lean and a proof is out of reach.
- A390468 conjecture 1 follows directly from the known closed forms of A147562 and A139250 at
  powers of 2 (Applegate, Pol, Sloane), so it is essentially known.
- A376182 (a triangle is a permutation of N): its rows are rearrangements of the rows of
  A246696, which the OEIS already states is a permutation.
- A403639 is Erdős problem 635 (t = 2); left for an Erdős-sourced import.

## Next step

Another family should review the A384162 draft (the run definition and the "exactly one mark per run" reading are
the points to check); after locking, `Proof.lean` is one line. Among the rest, A398180,
A392210 and A378277 look like the quickest proofs.
