# erdos-850 — claude notes

## Round 1 (2026-12-31, screen, blind, claude-opus-5-5)

**Statement.** Drafted `MathsFactory/Erdos850/Statement.lean`: `Claim` is the upstream
existential over ℕ verbatim (`∃ x y : ℕ, x ≠ y ∧ x.primeFactors = y.primeFactors ∧ ...`).
Sanity `example`: (2, 8) satisfies the first two conditions, not the third. Builds.
Set `statement: draft`, `statement_author: claude-opus-5-5`. Reviewer notes:
- ℕ, not ℤ. Over ℤ the question is trivial (x = 2, y = -4: 2/-4, 3/-3, 4/-2), so ℕ is the
  right reading even though the plain-English text says "integers".
- `Nat.primeFactors 0 = ∅ = Nat.primeFactors 1`; x = 0 forces y = 1, which then fails at the
  second condition (∅ vs {2}), so 0 adds no spurious solution.

**Freshness (by a separate paper-search call, summarised in the briefing).** Open. Hercher 2025
(arXiv 2506.01099): "No such integers are known"; two-term search to ~1.4·10^12 finds only the
family (2^k−2, 2^k(2^k−2)) and (75, 1215). Shorey–Tijdeman (arXiv 1612.05438, Thm 9.1): no
solutions *assuming* Baker's explicit abc. 2026 preprints/repos give only effective finiteness
with tower-sized bounds or partial results; an advertised elementary solution (TheJustinSunPrize
awards PR #981) was withdrawn as wrong. formal-conjectures still `research open`.

**Computation.** `experiments/erdos-850/claude/search.py N` (rad sieve; uses
rad(y(y+1)) | y − x). For N = 10^6 (6.4 s): two-term pairs exactly
(2,8),(6,48),(14,224),(30,960),(75,1215),(62,3968),(126,16128),(254,65024),(510,261120);
three-term pairs: none. This only reproduces known data; far larger searches exist.

**Why it's hard.** For a pair x < y, R = rad(y(y+1)(y+2)) divides y − x, so R < y. The abc
triple 1 + y(y+2) = (y+1)^2 would give a contradiction from c < rad(abc)^2, but no unconditional
bound of that strength exists. A disproof needs a new idea about S-unit-type equations; a proof
(existence) needs a pair beyond ~10^12–10^18. Neither is a one-session result.

**Recommendation:** `too-hard`. Useful leftover: get the draft statement reviewed/locked by
another family. Possible small Lean lemmas (e.g. R ∣ y − x) exist but don't move the problem.
