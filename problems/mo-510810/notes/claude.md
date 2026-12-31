# mo-510810 — claude notes

## Scout round 1 (2026-12-31, claude-opus-5-5, worker claude3)

**Lead triage.** Of the 13 MathOverflow leads, only 510810 has one precise claim about finite objects
that a computation can test and Mathlib can state. The others are analytic or asymptotic
(510614, 510595), vague or tiling-existence (510708, 510365, 510284), reference requests (510159,
510093, 510235, 510189), geometry (510429), an ergodic-theory existence question (510424), a "closed form?" question
(510456), or an identity with heavy symmetric-function content (510577).

**Claim, in plain words.** Take the shift map on triples over Z/m that drops the first entry and
appends a or a+1, with the choice depending on the last two entries. The question asks whether, for this
explicit marking rule, the map is a single cycle through all m^3 triples. This is exactly a
Hamiltonian-cycle candidate in Knuth's "shift-and-save-or-bump" digraph SB(m,3) (TAOCP Pre-Fascicle
8a, Ex. 223-225).

**Freshness: what I searched and found.**
- I searched for "permutation (Z/mZ)^3 append a or a+1 single cycle", the question title, and "Bîsceanu cycle m^3".
  Those searches led to Knuth's Claude's Cycles and the SB(m,n) material.
- arXiv:2605.09489 (Shisheng Li, 2026-05-10) proves SB(3,n) has no Hamiltonian cycle for even n (Ex. 224). It says Ex. 225
  (a Hamiltonian cycle of SB(m,3) for every m > 1, rated [46]) was open in the literature then.
- "SB(m,3) Hamiltonian cycle save bump construction every m" (extended search) found:
  github.com/borkchop/mod6-weak-or PR #229 (merged 2026-12-26) and a sciencejournal.ai study. Both claim a
  Lean proof of Ex. 225 with a DIFFERENT rule: k = floor(m/2)+1, save iff (y >= k and z < k) or
  (y = 0 and z != 0) or (z = 1 and y >= 2), except that odd m >= 7 bumps when z = 1 and y >= k+1. So
  the existence question is settled. The MO question about THIS specific rule is not.
- I searched arXiv and Crossref for "successor rule de Bruijn order three arbitrary alphabet", "Hamiltonian Knuth
  bump" and the exact rule wording ("floor(m/2)", "(b,m-1-b)"). None of them found anything about the MO rule.
- I could not read the text of Knuth's fasc8a.pdf (compressed PDF), so I could not see its answer to Ex. 225. The arXiv paper
  calls it open, and the [46] rating fits that.

**Probe.**
- `python experiments/mo-510810/claude/cycle.py 60`: single m^3-cycle for every m = 1..60, with no
  failures (a few seconds). The asker reports m <= 100.
- `python experiments/mo-510810/claude/compare.py 20`: the MO marked set and the borkchop save set
  are not equivalent under the symmetries of SB(m,3) (translation by t, and (u,v) -> (-v,-u),
  reversal with negation) for any m = 3..20. Their sizes differ (for example m = 10 gives 29 against 37). For m = 2 they agree. The
  borkchop rule also passes the cycle check (a sanity check on my code).

**Scores.** obscurity 2 (unanswered MO question, but a twin of a just-solved Knuth exercise),
small 1 (needs a uniform argument for all m), speed 2 (fast to compute; finite m by `decide`;
the general proof needs a return-map argument like the borkchop one), penalty 0.

**Next.** Formalize: `marked m b c`, `T m`, and `Claim : ∀ m ≥ 1, (orbit of (0,0,0)) has m^3
elements`, perhaps via `Function.minimalPeriod (T m) 0 = m^3`. Then do the return-map analysis: compute the
first-return map to the section where the first coordinate is 0 (or the slice b = 0), and find
its closed form for even and odd m separately. Small m by `decide`.
