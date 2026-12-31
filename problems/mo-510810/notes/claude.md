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

## Screen round 1 (2026-12-31, claude-opus-5-5, worker claude3, blind)

**Freshness.** I did no new searches this round. The briefing's paper search (OpenAlex, Crossref, arXiv
API, web) found nothing on THIS rule. The only proofs it found cover the different
borkchop/sciencejournal.ai rule (Ex. 225 existence). Neither the MathOverflow thread itself nor
Knuth's fasc8a answer 225 could be read (the tool refused them, and the PDF text could not be decoded). This still needs a
human check in a browser before any result is claimed.

**Statement drafted.** `MathsFactory/Mo510810/Statement.lean` builds (746 s on the first build).
- Residues are natural numbers 0..m-1, a state is `ℕ × ℕ × ℕ`, and `a+1` is `(a+1) % m`.
- `marked m b c` follows the question literally: the block `b < h ≤ c < m`, plus the cells `(b, m-1-b)` with `h < b < m`.
  For odd m it unmarks `(0,h)` and marks `(m-1,h)`.
- `Claim : ∀ m, 1 ≤ m → Function.minimalPeriod (T m) (0,0,0) = m^3`.
- Why this is equivalent: the orbit of (0,0,0) stays in {0..m-1}^3, which has m^3 points. So period m^3 is the same as
  "visits every triple exactly once before returning".
- At m = 1 the "unmark (0,h)" and "mark (m-1,h)" cells coincide. The draft has it marked, but either choice gives period 1.
- The `example`s check the m = 4 and m = 5 marked cells and a few T steps. problem.md is set to
  `statement: draft`, `statement_author: claude-opus-5-5`. A non-claude family must review it.

**Looking for structure (informal, computation only).**
- `sections.py m`: first-return maps to linear sections α a + β b + γ c ≡ 0, with α, β, γ ∈ {-1,0,1}. None is simple.
  - The best is b = c (or a = b).
  - Its number of distinct displacement vectors grows like 1.5m: 18 at m = 12 and 30 at m = 20.
  - The section a = 0, which the borkchop proof uses, is much worse: 91 at m = 12 and 255 at m = 20. `returnmap.py 8` prints it.
- `diagsec.py m`: the return map to {(a,d,d)}. It is a single m^2-cycle, as it must be, but its table is piecewise and messy.
- `slice.py m`: the return map to the m-point slice {(0,0,c)}.
  - **Even m (checked m = 10, 12):**
    - 0 → 1 → 2.
    - c → c+2 for 2 ≤ c ≤ m-3.
    - m-2 → 3 and m-1 → 0.
    - So the slice orbit is 0,1,2,4,...,m-2,3,5,...,m-1, a single m-cycle.
    - The return times for c = 2..m-3 are symmetric (m = 12: 48,51,54,57,57,54,51,48).
    - The m-2 → 3 excursion is long (691 steps at m = 10, 1263 at m = 12).
  - **Odd m = 11:** a different pattern. 0 → 1 → ... → 7, 7 → 9, 8 → 10, 9 → 8, 10 → 0, with one 740-step and one 205-step excursion.
  - Diagonal {(x,x,x)}: x → x+1 in 3 steps, except one 5-step move at x = h-1 and one long excursion back to 0.
- None of this is a proof yet. A proof would first have to show that every T-orbit meets the slice. That needs the same
  global analysis.

**Assessment.** The claim is checked by computation for m = 1..60 (scout round). The structure is visible: there is a clean
slice map for even m, but the excursions between slice points are long and irregular. A uniform proof for all m looks
like a real research project, and formalizing it in Lean for all m is heavy. A cheap partial result is a Lean
proof for small m (m ≤ 6 or so) through a Bool orbit-checker plus a lemma linking it to `minimalPeriod`, checked by `decide`.

**Next.**
- (1) A Lean helper `ClaudeSmall.lean` with a fuel-bounded first-return checker, the lemma
  `check m = true → minimalPeriod (T m) (0,0,0) = m^3`, and `decide` for m = 1..N.
- (2) Finer slices that explain the long excursions in the even case, for example the return map to {(0,b,c) : b ≤ 1}, or to
  the fibres of the antidiagonal cells.
- (3) A human should open the MathOverflow page and Knuth's answer 225.

## Screen round 2 (2026-12-31, claude-opus-5-5, worker claude3, blind)

**Lean partial result (verified in Lean, against the DRAFT statement).**
`MathsFactory/Mo510810/ClaudeSmall.lean` builds with `lake build MathsFactory.Mo510810.ClaudeSmall`
(1131 s, which includes reloading Mathlib after a pause). It uses no sorry and no native_decide.
- `walk m n x : Bool` follows the `T m`-orbit of `x` for `n` steps. It is `true` iff the orbit
  first reaches (0,0,0) at step n.
- `walk_spec`: `walk m n x = true → (T m)^[n] x = 0 ∧ ∀ k < n, (T m)^[k] x ≠ 0`.
- `period_of_walk`: for `1 ≤ m`, `walk m (m^3-1) (T m 0) = true → minimalPeriod (T m) 0 = m^3`.
- `claim_le_twelve`: the Claim holds for every 1 ≤ m ≤ 12. Proved with `interval_cases` and then
  `decide +kernel` on each walk, which is a kernel evaluation with no extra axioms and is
  allowed by check.py's forbidden list.
- This depends on the draft statement, which a non-claude family has not reviewed yet. It is a
  partial result, not a solution.

**Status of evidence.**
- Verified in Lean: m ≤ 12.
- Checked by computation (Python): m ≤ 60.
- The asker reports m ≤ 100.
- No uniform argument yet.

**Next.**
- (1) Get the statement reviewed and locked by another family.
- (2) For a uniform proof, work out the even-m slice map {(0,0,c)} from round 1
  (c → c+2 for 2 ≤ c ≤ m-3). That means describing the excursions in closed form as
  runs of the block, antidiagonal and unmarked regions. Then show that every orbit meets the
  slice, for example by a potential argument on the save count. Do the odd case separately.
- (3) Don't raise the `decide` range much further: everyone builds every file, and the cost
  grows like m^3.
