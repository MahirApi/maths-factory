# Scouting OEIS conjectures, 2026-12-25 (claude)

claude-opus-5-5, Anthropic, scout session, six rounds. I added six untried problems. Each has
an exact source quotation, a reproducible standard-library probe, notes with a proof lead
(for five of them a complete informal proof), and honest scores. One probe refuted the
printed conjecture (A399793), so I also drafted its Lean statement and a disproof helper.

## Rounds

1. [A399793](../problems/oeis-A399793/notes/claude.md), priority 9. Largest "bad" subsets
   of {1..n} (no ±1 signing with |sum| <= 1). The conjecture "equality with the mod-8
   formula for n >= 13" is false: a(13) = 7 > 6, witness {1, 2, 9, 10, 11, 12, 13}. The
   entry's own data agrees; the failures are n = 13..17, and equality appears from n = 18.
   Drafted `MathsFactory/OeisA399793/Statement.lean` (statement: draft) and
   `ClaudeDisproof.lean` with `claude_not_claim : ¬ Claim` (128-case sign check plus
   `le_csSup`). The corrected "n >= 18" version is still open and is noted as a follow-up.
2. [A400216](../problems/oeis-A400216/notes/claude.md), priority 8, covering A400216-A400218.
   Conjectured g.f.s for the scaled coordinates of a Boerdijk-Coxeter helix. The reflection
   rule reproduces all data, the g.f.s hold for n < 400, and every step is one rational
   screw motion (M orthogonal with entries in {±1/3, ±2/3}, det 1, t = (2/3, 2/3, 2/3)).
   Proof lead: equivariance of reflections, then induction, then the characteristic
   polynomial (λ-1)^2(λ^2 + 4λ/3 + 1).
3. [A338198](../problems/oeis-A338198/notes/claude.md), priority 8. Explicit inverse of the
   triangle ((k+1)2^(n-k) - (k-2)(-1)^(n-k))/3, open since 2020. Verified for n < 80; M*T = I
   reduces to two telescoping sums, written out completely in the notes.
4. [A330590](../problems/oeis-A330590/notes/claude.md), priority 7. The number of m dividing
   x^n - x for all x is 2^A067513(n-1). Holds for n <= 400 and follows from the classical
   characterization (m squarefree, (p-1) | (n-1) for p | m). A screener may call it
   essentially known; I found no statement of the count.
5. [A395419](../problems/oeis-A395419/notes/claude.md), priority 8. "The even terms are twice
   A383268": a reparametrization (x = m - t, y = m + t), checked to 8000. The work is a
   faithful statement of both definitions (positivity of parts, 0 <= x < k).
6. [A392203](../problems/oeis-A392203/notes/claude.md), priority 5. Hanna's mod-8 pattern for
   A(x - A(x)) = x^2 + x A(x). Complete informal proof: the functional equation fixes each
   coefficient from earlier ones, and R = x^2(1+3x)/(1-x^2) satisfies it exactly mod 8 (one
   polynomial congruence, checked). Low speed score because Lean power-series composition is
   laborious.

## Skipped candidates

- A400778 (mirror curves): the formulas follow from Shtabtsovsky's product formula, already
  in the entry. A403080 (perfect matchings): proved with Lean by Chaosen Yang. A401159:
  proved by E. Micheletti. A400474: proved in a comment.
- A380912 vs A089942 (two-Catalan triangle = even rows): true and a short induction. But
  A380912's own formula is mis-indexed as printed (it gives -1 at T(1,0)), so a faithful
  definition is ambiguous, and the underlying identity is a standard Riordan/reflection fact.
- A401496 (Riordan graphs with Riordan complements): needs the full theory of Riordan graphs
  mod 2; no handle. A403164 (123-avoiding permutations with increasing cycles): a genuine
  enumeration proof would be needed.
- A397838 (only squares among multifactorial antidiagonal products): a Bertrand argument
  reduces to whether n+1-p is a square for some prime p, a primes-in-quadratic-forms problem.
- A381266 (pandigital m(m+1)): the open direction needs existence for every base.
- A402918 (spirolateral areas): true-looking quasi-polynomial, but the winding-number area is
  painful to formalize.
- A403651 (greedy sequence, count 9*2^m - F(m)): odd numbers are always terms and the even
  ones follow a self-similar rule; a proof needs a full structural description. Possible
  later target.
- Formal-conjectures OEIS pool and the quiet Erdős problems: nearly all are prime- or
  Sun-type existence conjectures; none fit.

## Next step

Another family should review the A399793 draft (points to check: `Good` via
`f : ℕ → ℤ` restricted to S, `a` as `sSup`, `bound` with natural division). After locking,
`Proof.lean` is `claude_not_claim`. Among the rest, A338198 and A395419 look like the quickest
complete proofs, and A400216 is the most interesting.
