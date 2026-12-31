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

## Screen round 3 (2026-12-31, claude-opus-5-5, worker claude3, blind)

**Freshness.** I did no new searches. The same caveat stands: nobody has read the MathOverflow thread or Knuth's answer 225.

**Closed form of the slice return map (checked by computation, m = 2..80).**
`python experiments/mo-510810/claude/slicepat.py 2 80` runs in a few seconds. Let S = {(0,0,c) : 0 ≤ c < m}, and
let P be the first-return map of T_m to S, written as a map c ↦ c' on S. Let h = floor(m/2). For every m = 2..80:
- (i) Every T-orbit meets S. The return times over all c sum to exactly m^3, so the excursions from S
  cover the whole cube.
- (ii) P is a single m-cycle.
- (iii) P has an explicit closed form in three cases:
  - **m even, m ≥ 6:** 0→1, 1→2, c→c+2 for 2 ≤ c ≤ m-3, m-2→3, m-1→0.
    The cycle is 0,1,2,4,…,m-2,3,5,…,m-1.
  - **m ≡ 1 (mod 4), m ≥ 9:** c→c+1 for 0 ≤ c ≤ h-1, h→h+3, h+1→h+2, c→c+2 for h+2 ≤ c ≤ m-3,
    m-2→h+1, m-1→0. The cycle is 0,1,…,h,h+3,h+5,…,m-2,h+1,h+2,h+4,…,m-1.
  - **m ≡ 3 (mod 4), m ≥ 7:** c→c+1 for 0 ≤ c ≤ h+1, c→c+2 for h+2 ≤ c ≤ m-3, m-2→h+3, m-1→0.
    The cycle is 0,1,…,h+2,h+4,…,m-2,h+3,h+5,…,m-1.
  - **m = 2..5:** P is c→c+1, or covered by the formulas above.
- (i) and (ii) together give the Claim for m ≤ 80, by computation. The Python check of
  `cycle.py` already covered m ≤ 60.
- Return times. Most return times form arithmetic runs, for example 3 more per step in c, and they are symmetric about the middle.
  There are a few long excursions:
  - even m: from m-2;
  - m ≡ 1 (mod 4): from h and from m-2;
  - m ≡ 3 (mod 4): from h+1 and from m-2.
  - The run at the start is 1 (from c = 0) and then 6m+c-ish (m=31: 98,102,105,…). I did not fit exact formulas.

**What a uniform proof needs (informal plan).**
- (a) Prove the closed form of P. For each c, describe the T-orbit of (0,0,c) until it first returns to S,
  as a concatenation of runs through the regions: the block b<h≤c, the antidiagonal cells, and the
  unmarked region. Most excursions have length O(m). The long ones (Θ(m^3) in total) are the hard part.
- (b) Show that every point of the cube lies on one of these excursions. It is enough to show that the
  return times sum to m^3, which follows from exact formulas for the times. One could also show that T has no cycle avoiding S.
- (c) In Lean, (a)–(b) would mean proving orbit-segment lemmas parametrised by m. That is heavy but mechanical.
  The borkchop proof of the sibling rule (Ex. 225) took this route.

**Assessment.** The problem now reduces to a clean and verifiable statement: a 3-case closed form of an m-point return
map, plus a time count. Even so, the long excursions still have no closed-form description, and that is the real work.
The status is `promising`, and the next session should be a deep one.

**Next.**
- (1) The statement must be reviewed and locked by a non-claude family.
- (2) Deep session: decompose the long excursion from (0,0,m-2), for even m, into sub-returns to a 2D section such as
  {b = 0} or {(x,y,y)}, and find exact formulas for all return times. Then check that the sum is m^3 symbolically.
- (3) A human should check the MathOverflow thread and Knuth's answer 225 (fasc8a).

## Deep round 1 (2026-12-31, claude-opus-5-5, worker claude3, informed)

**Freshness.** I did no new searches beyond the briefing's paper search, which found nothing on THIS rule. I read the
borkchop PR #229 page (via WebFetch) for its proof outline only. Its approach is section x=0, then slice y=0,
explicit first-return formulas per region, then kernel `decide` for m ≤ 10. I read openai.md, which only
contains the statement review. The MathOverflow thread and fasc8a answer 225 are still unread by anyone.

**New idea: a cycle-joining reduction to the antidiagonal fibres. It works.**
Let Y be the set of states (a,b,c) where (b,c) is an antidiagonal cell (b, m-1-b) with h < b < m. Write a point of Y
as (a,i), with i = b-h, so i ∈ [1,h-1] for even m and i ∈ [1,h] for odd m. Let the "base rule" be the full marked set
minus the antidiagonal cells:
- for even m, this is the block b<h≤c;
- for odd m, it is the block minus (0,h), plus (m-1,h).
Off Y, T agrees with the base rule T_base. On Y, T saves, and a save is a bump applied to (a-1,b,c). So the
first-return map of T to Y is
  **R(a,i) = R_base(a-1, i)**, with return time t_base(a-1,i),
where R_base and t_base are the first-return map and time of T_base to Y. The excursions from different Y points are
disjoint, because T is injective. So **if Σ t_base = m^3 and R is a single cycle on Y, then T is a single m^3-cycle.**
More precisely, the minimal period of any y ∈ Y equals the sum of the times along its R-cycle, which is
Σ_Y t = m^3.

**Closed forms. Checked by computation for every m = 6..101 (`timecheck.py 6 101`, about a minute) and m = 4,5.**
Even m = 2h, i ∈ [1,h-1]. R_base(a,i), with the time t in brackets:
1. a=0: i=1 → (m-2,1) [18h-6]; i≥2 → (m-1,i-1) [9h-3i]
2. 1 ≤ a < i: → (m-1-i, a) [6h-1-3i]
3. i ≤ a ≤ h-2: → (m-2-i, a+1) [6h-4-3a]
4. h-1 ≤ a ≤ m-2-i: → (i-1, m-2-a) [3h+1+3i]
5. m-1-i ≤ a ≤ m-2: → (i, m-1-a) [9h-2-3a]
6. a=m-1: i<h-1 → (m-2,i+1) [9h-3-3i]; i=h-1 → (m-1,h-1) [6h+2]

Odd m = 2h+1, i ∈ [1,h]. R_base(a,i) [t]:
1. a=0: i=1 → (0,1) [6h+5]; i=2 → (m-3,1) [6h-4]; i≥3 → (m-1,i-1) [9h+6-3i]
2. 1 ≤ a ≤ h-1:
   - (a,i) = (h-1,h) → (h+1,h-1) [6h+4];
   - a ≤ i-3 or a = i-1 → (m-i, a) [6h+5-3i];
   - a = i-2 → (m-1-i, a+1) [6h-4-3a];
   - a ≥ i → (m-1-i, a+1) [6h-1-3a]
3. h ≤ a ≤ m-1:
   - (h,h) → (h,h) [3h+2]; (m-1,1) → (m-1,1) [9h]; (m-1,h) → (m-1,h) [6h+5];
   - i = h and h+2 ≤ a ≤ m-2 → (h, m-1-a) [9h+4-3a];
   - a ≤ m-2-i → (i-1, m-1-a) [3h+1+3i];
   - a = m-i → (i-1, m-1-a) [9h+1-3a];
   - otherwise → (i, m-a) [9h+4-3a]
- The scripts are `evenR.py` and `oddRcheck.py` (maps), `timefit.py` (affine fits per branch) and `timecheck.py`
  (maps, times, and Σ = m^3).
- The time sums are piecewise polynomials of degree 3 in h. They equal m^3 for 48 values of each parity, so the
  identity holds for all m ≥ 4.
- R = R_base(·-1, ·) is a single cycle on Y. This was checked for even m = 4..60 (`evenR.py`) and odd m = 3..81
  (`oddRcheck.py`).
- This gives a second, independent computational confirmation of the Claim up to those m.
- Every return time is O(m). There are no Θ(m^3) excursions any more: the earlier slice {(0,0,c)} hid them.

**Why R is a single cycle, even m (informal, from the formulas).**
- R alternates between "high" points (a ≥ h) and "low" points (a < h). So R is a single cycle iff G = R² restricted to
  the high half is a single cycle on h(h-1) points.
- In coordinates u = m-1-a ∈ [0,h-1], i ∈ [1,h-1], the map G is a billiard:
  - for i ≤ u: (u,i) → (u,i-2) when i ≥ 3; (u,2) → (0,u-1); (u,1) → (1,u+1) when u < h-1; (h-1,1) → (0,h-1);
  - for i ≥ u+2: (u,i) → (u+2,i);
  - on i = u+1: (u,u+1) → (u+1,u) when u ≥ 1, and (0,1) → (1,1).
- The R-orbit printed by `evenRorb.py 14` shows the zigzags this produces.
- Return map of R to the slice a=0: (0,i) → (0,i+1) in 2i+2 steps for i ≤ h-2, and (0,h-1) → (0,1) in one long
  sweep (`evenR2.py`). The slice {a ∈ {0,1}} is better: (0,i) → (0,i+1), (0,h-1) → (1,h-1),
  (1,i) → (1,i-1), (1,1) → (0,1). It is one 2(h-1)-cycle with explicit zigzag excursions.
- I have not yet written down the odd billiard.

**Status of evidence.**
- Verified in Lean: m ≤ 12 (ClaudeSmall.lean, against the now-LOCKED statement; not rebuilt this round).
- Checked by computation: the Claim for m ≤ 80; the reduction formulas for m ≤ 101.
- There is no proof for general m yet.

**Plan for a full proof (next rounds).**
- (P1) Excursion lemmas. Each base excursion (`excursion.py m i` prints them) is a concatenation of a bounded number of
  runs in which T^3 acts as translation by a fixed vector in {0,1}^3, for example (u,3,v) → (u+1,3,v+1) with a save
  in the middle. In Lean, prove one generic run lemma: if the three cells hit at each step of a run are of the
  stated type, then T^[3n] x = x + n·v. Then prove each R_base branch as a few runs. There are about 9 branches
  for even m and about 15 for odd m. This is the bulk of the work.
- (P2) R is a single cycle. Do this through the slice-return map {a ∈ {0,1}} (even) and its odd analogue, again with
  run lemmas on the 2D billiard.
- (P3) The time sum Σ t = m^3, as a Finset sum identity.
- (P4) Glue: minimalPeriod T y0 = Σ over the R-cycle of t; then move from y0 to (0,0,0) by an explicit short path,
  or because minimalPeriod is constant on an orbit. Use ClaudeSmall for m ≤ 12, or m < 6.
- Before Lean, write the excursion phases out by hand for even m to confirm the run structure, starting with
  branch 4 (constant time 3h+1+3i) and branch 1a (the longest, 18h-6).

## Deep round 2 (2026-12-31, claude-opus-5-5, worker claude3, informed)

**Goal of the round: step (P2), that R is a single cycle on Y, for both parities.** I give an informal proof that
assumes only the closed forms of R_base from deep round 1. No new freshness searches this round.

**Reduction lemma (informal, standard).** Let F be a bijection of a finite set X and S ⊆ X a subset that every F-cycle
meets. Then the first-return map F_S is a bijection of S, and F is a single cycle iff F_S is a single cycle.
It is applied three times below. The excursions of T from the points of Y partition the cube exactly when Σ t = m^3
(step P3), so R is a bijection of Y.

**Even m = 2h. Informal proof that R is one cycle, from the round-1 formulas.** (`evenG.py 6 200`: OK)
- Split Y into high points (a ≥ h) and low points (a < h), with h(h-1) points each. R maps high to low and low to
  high. I checked this branch by branch on the formulas, and `evenG.py` confirms it.
  - With u = m-1-a, a high point (u,i) goes to the low point (i-1, u) if u ≥ i, and to (i, u+1) if u < i.
  - A low point (a,i) goes to a high point (u',i'), case by case:
    - a=0: (1, i+1) if i < h-1, and (0, h-1) if i = h-1;
    - a=1: (1,1) if i = 1, and (0, i-1) if i ≥ 2;
    - 2 ≤ a ≤ i: (i, a-1);
    - a ≥ i+1 (and a ≥ 2): (i+1, a).
- Composing the two gives G = R² on the high points. It is exactly the billiard stated in round 1, and I re-derived
  it by hand this round.
- **Every G-orbit reaches {u ≤ 1}.**
  - Above the diagonal (i ≥ u+2), u grows by 2 until u ∈ {i-1, i}.
  - On the line i = u+1, the point steps to (u+1, u), which lies on or below the diagonal.
  - On or below the diagonal (i ≤ u), i drops by 2 until i ≤ 2. Then it jumps to u ∈ {0, 1}.
- **The first return to {u ≤ 1} is one 2(h-1)-cycle**: (0,i) → (0,i-1) for i ≥ 2, (0,1) → (1,1),
  (1,i) → (1,i+1) for i ≤ h-2, and (1,h-1) → (0,h-1). The excursions are explicit:
  - (0,i) passes (0,i), (2,i), …, then (i,i) or (i-1,i)→(i,i-1), and then (i, ·) going down in steps of 2 to (i,2). From
    there it jumps to (0,i-1).
  - (1,i) climbs in the same way through odd u to (i,1). From there it goes to (1,i+1), or to (0,h-1) if i = h-1.
- By the reduction lemma, G is one cycle on the high points. Because R alternates between high and low, R is one cycle on
  Y, with |Y| = 2h(h-1).

**Odd m = 2h+1. New: the R-map in billiard coordinates.** (`oddL.py 7 101`: matches for every odd m except m = 5)
- L-points are (a,i) with 1 ≤ a ≤ h. H-points are written (u,i) with u = (m-a) mod m ∈ [0,h], so a = 0 is u = 0.
- H(u,i) with u ≥ 1:
  - if u ≥ i+1 or u = i-1, it goes to L(i-1, u); when i = 1 this is the H-point (0,u) instead;
  - otherwise it goes to L(i, u+1), except that for i = h it goes to L(h, u).
- H(0,i): i=1 goes to H(1,1); i=h goes to H(1,h); every other i goes to L(i,1).
- L(1,i): i=1 goes to H(0,1); i=2 goes to H(3,1); i ≥ 3 goes to H(1,i-1).
- L(a,i) with a ≥ 2:
  - if a ≤ i-2 or a = i, it goes to H(i, a-1);
  - otherwise it goes to H(i+1, a), which is the L-point (h, a) when i = h.
- Every H-point reaches L within at most 3 steps of R. So R is one cycle iff Λ, the first return of R to the h² L-points,
  is one cycle.

**Closed form of Λ for h ≥ 4** (`oddLam.py 9 201`: it matches the first return computed from the R_base formulas for
every odd m = 9..201, and Λ is a single h²-cycle in every case):
- a = 1: (1,1)→(1,2); (1,2)→(3,1); (1,3)→(1,1); (1,i)→(i-1,2) for i ≥ 4.
- a = 2: (2,1)→(2,3); (2,2)→(2,1); (2,3)→(1,4); (2,i)→(i,1) for i ≥ 4.
- 3 ≤ a ≤ h-1:
  - i ≤ a-3 or i = a-1: → (a, i+2);
  - i = a-2: → (a-1, a-1);
  - i = a or i ≥ a+2: → (a-2, i);
  - i = a+1: → (a-1, a+2); the exception is (h-1, h) → (h, h-1).
- a = h: i = h-2 → (h-1,h-1); i = h → (h-2,h); any other i → (h, i+1).

**Every Λ-orbit reaches S = {a ≤ 2}.**
- Below the diagonal (i < a), a is fixed and i grows strictly, until the point leaves through (a-1,a-1) or (a,a+1).
- On or above the diagonal, a strictly decreases. The one detour is (h-1,h)→(h,h-1)→(h,h)→(h-2,h).

**The first return of Λ to S is one 2h-cycle.** I checked it for every h = 4..100:
- (1,1)→(1,2)→(2,2)→(2,1)→(2,3)→(1,4), then →(2,5)→(2,4)→(1,6)→(2,7)→(2,6)→…, following
  (1,2k)→(2,2k+1)→(2,2k)→(1,2k+2);
- at the top: for even h, (1,h)→(2,h)→(1,h-1); for odd h, (2,h-1)→(1,h);
- then down the odd column: (1,2k+1)→(1,2k-1)→…→(1,3)→(1,1).

The excursions are explicit straight runs. For example, (1,2k) goes (2k-1,2), (2k-1,4), …, (2k-1,2k), then
(2k-2,2k+1), (2k-4,2k+1), …, down to (2,2k+1). By the reduction lemma, Λ is one cycle, and so R is one cycle on Y
(|Y| = mh).

**P3 (the time sum).**
- For fixed parity and h ≥ h0 (about 4), Σ t is a finite sum of affine functions over index ranges with affine endpoints.
  So it is a polynomial of degree ≤ 3 in h.
- It equals m^3 for 48 values of h of each parity (`timecheck.py`). So the identity Σ t = m^3 holds for all such h. That
  is a rigorous argument once the branch structure is fixed.

**Where the proof stands.** The Claim for all m now follows from (P1): the round-1 closed forms of R_base and t_base,
for each branch. P2 and P3 are done informally, as above. P1 is checked by computation for m ≤ 101 but not proved.
- `runs.py m i` splits each base excursion into maximal runs on which T^3 is translation by v ∈ {0,1}^3. At m = 20 an
  excursion has 4 to 6 runs. The run lengths are affine in a, but the run pattern changes at a few more breakpoints
  than the time formulas have (for example a = 7, 8 at m=20, i=3).
- So proving P1 means proving one generic run lemma and about 25 to 35 short run patterns, parametrised by (h, a, i).

**Next.**
- (1) Prove P1 for even m by hand from the `runs.py` output: list each branch's run pattern with affine lengths,
  then check the patterns symbolically by script for m ≤ 200.
- (2) In Lean, write the generic run lemma (T^[3k] x = x + k·v under cell hypotheses) in `ClaudeRuns.lean`, and
  the reduction lemma (cycle of a first-return map ⇒ minimalPeriod) as a general `Function` lemma.
- (3) The full Lean formalization is large, at least several sessions. The billiard proofs (P2) are easy to formalize
  once the R formulas are lemmas.

## Deep round 3 (2027-01-01, claude-opus-5-5, worker claude3, informed)

**Goal: the Lean glue (P4) that every version of the full proof needs.** No new freshness searches.

**Verified in Lean:** `MathsFactory/Mo510810/ClaudeGlue.lean` builds with
`lake build MathsFactory.Mo510810.ClaudeGlue` (704 s, mostly reloading Mathlib). It has no sorry and no native_decide,
and it is fully generic: any type α and any map f. It does not import the Statement.
- `FirstReturn f r t S` is a structure with four fields. For every s ∈ S: `t s > 0`; `f^[t s] s = r s`; `r s ∈ S`; and
  `f^[j] s ∉ S` for 0 < j < t s.
- `psum r t y j` is the sum of t over the first j points of the r-orbit of y. `psum_eq_sum` rewrites it as a Finset.range sum.
- `FirstReturn.visit_eq_psum` says every visit of the f-orbit of y to S happens at a time `psum j`.
- `minimalPeriod_eq_psum`: if y ∈ S, r^[k] y = y, and r^[j] y ≠ y for 0<j<k, then
  `minimalPeriod f y = psum r t y k`.
- `sum_cycle_eq`: if r maps a Finset s into itself and y has r-period exactly `s.card`, then the sum along the cycle
  is `∑ x ∈ s, t x`.
- `minimalPeriod_eq_sum`: the combination of the two. So **minimalPeriod f y = ∑_{x∈s} t x**.
- `iterate_run`: a generic run lemma. If g agrees with d along the first n points of the d-orbit of x, then g^[n] x = d^[n] x.
  With d a translation by v, applied to g = (T m)^[3], it gives the run steps of P1.

**How the final proof would use it.**
- Take f = T m, s = the Finset of antidiagonal-fibre states Y, r = R, and t = the explicit return times.
- P1 supplies `FirstReturn`.
- P2 says R has period |Y| at some y0 ∈ Y.
- P3 says Σ t = m^3.
- Then `minimalPeriod (T m) y0 = m^3`. To move to (0,0,0), use Mathlib's `Function.minimalPeriod_apply_iterate`, plus an
  explicit short path from y0 to (0,0,0). For example, at even m, (0,0,0) lies on the base cycle C_0, and so does the fibre
  of (m-1,0). Alternatively use the fact that (0,0,0) is in the single orbit. Small m come from ClaudeSmall (m ≤ 12).

**New observation (computation, m = 12 and 14 via `blockcycles.py`).**
- For even m = 2h, the block-only rule T_base has exactly h cycles C_0, …, C_{h-1}. C_k passes through (0,0,k+1) for
  k ≥ 1, and through (0,0,0) and (0,0,1) for k = 0.
- The lengths are L_k = 3m+2 + 6k(m+k+1). At m=12 that gives 38,122,218,326,446,578, and at m=14 it gives 44,…,800. In both
  cases Σ L_k = m^3.
- The fibre of each antidiagonal cell meets these cycles in a "tent" pattern of indices. At m=14, the fibre of the cell
  (8,5) meets the cycles 6,6,5,4,3,2,1,2,3,4,5,6,6,5.
- This could allow a cleaner cycle-joining proof: show T_base's cycle structure, then use the R-map. I have not pursued it.

**Range of evidence (unchanged).**
- Lean: m ≤ 12, plus the generic glue.
- Python: the Claim for m ≤ 80, and the reduction formulas for m ≤ 101 (R's single-cycle property up to m = 201).

**Next.**
- (1) P1 for even m in Lean. Define `Ybase`, `Rb` and `tb` by the round-1 tables. Then prove `FirstReturn (T m) R t Y`
  branch by branch, using `iterate_run` on (T m)^[3] with translation vectors.
- (2) P3 as a Finset identity. Split Y by branch and use `Finset.sum_range` formulas, or use `decide` on a polynomial
  identity after `ring_nf`.
- (3) P2 in Lean, via the billiard on high points (even case).
- Budget note: each Lean build here costs about 12 minutes because Mathlib reloads. Batch the edits.

## Deep round 4 (2027-01-01, claude-opus-5-5, worker claude3, informed)

**Goal: step (P1) for every m, not only m ≤ 101. That is, prove the round-1 closed forms of R_base and t_base for
every m.** No new freshness searches. No Lean this round.

**New tool: `experiments/mo-510810/claude/symbolic.py`.** It runs the base-rule excursions symbolically, with
h, a and i as symbols. This is a computer-assisted proof of P1, not a Lean proof.
- **States.** A state (p,q,r) is a triple of affine forms in (h,a,i). A region is a list of integer linear constraints.
- **Deciding comparisons.** Every comparison the rule needs (p < h? p = m-1? is the state in Y? is it a special odd
  cell?) is decided by exact Fourier–Motzkin elimination. FM runs over the rationals, with Chvátal–Gomory rounding
  of every constraint, which is valid for integer points. So "infeasible" is always correct for integer points.
  When a comparison is not decided, the region is split in two.
- **Runs (acceleration).** On a run, the three coordinates keep their types (L = [0,h), H = [h,m)). T^3 then
  translates by v(types) ∈ {0,1}^3. The table is LLL, HHH → 111; LLH, HLH → 011; LHL, LHH → 110; HLL, HHL → 101.
  The run length k is the minimum distance to a type boundary, again found by region splits.
- **Inside a run.** Each pair of last two coordinates that gets evaluated is affine in the run index j, with slope 0 or 1
  per coordinate. So a hit index j* on a Y cell, or on one of the odd special cells (0,h) and (2h,h), is an exact
  affine form. The region is split on whether j* lies in the run, and where it does the run is cut at j*.
  Slope-2 pairs always have type (L,H), so they can never be Y cells. FM confirms this.
- **Leaves.** A leaf is reported OK only if the symbolic path reaches Y with the conjectured (a', i', t). These must be
  identically equal on the region, which is checked by FM both ways.

**Results (all printed "verified"):**
- `python experiments/mo-510810/claude/symbolic.py even 7`:
  - All 8 even branches of the round-1 table are verified for every h ≥ 7, that is every even m ≥ 14.
  - There are 25 leaf regions, the longest symbolic path has 24 steps, and nothing was undetermined.
- `python experiments/mo-510810/claude/symbolic.py odd 6`:
  - All 17 odd branch regions are verified for every h ≥ 6, that is every odd m ≥ 13.
  - There are 33 leaves and at most 14 steps.
  - The odd branch regions were rewritten as explicit disjoint polytopes, o1a…o3i in `odd_branches`.
- `… even 7 coverage` and `… odd 6 coverage`:
  - Symbolically, the branch regions partition the parameter region, with nothing uncovered and no overlaps.
  - Concretely, for h ≤ 60 they agree with the formulas in timecheck.py (t_even/conj_even, t_odd/conj_odd).
- `… even 7 selftest` and `… odd 6 selftest`: adding +1 to any component (a', i' or t) of any branch's formula
  is always caught. So the checker is not vacuous.
- `… even 7 trace`: prints, for every leaf, the path as a list of runs ("110 x(h-i-1) bump bump 011 x(h-1) save …")
  together with its region. **This is the blueprint for a Lean proof of P1.** Each leaf is at most about 24 runs and
  single steps with affine lengths.
- Runtime is a few minutes per command on this PC; I did not time it precisely.

**What this means for the whole proof.** It is computer-assisted plus informal; there is NO Lean proof for general m.
- m ≤ 12: verified in Lean (ClaudeSmall.lean).
- m ≥ 13: the proof is the chain P1 → P3 → P2 below.
- P1, the excursions from Y under the base rule: verified by symbolic.py for every m ≥ 13. The script is trusted
  but has no independent check.
- P3, Σ t = m^3:
  - For m ≥ 13 the branch structure is fixed, and every region is a polytope with unimodular constraints and
    vertices affine in h.
  - So Σ t is a polynomial of degree ≤ 3 in h for each parity.
  - timecheck.py found it equal to m^3 at 48 values of h for each parity, so the identity holds.
  - timecheck.py covered m = 6..101, so more than 40 of those values of h lie in h ≥ h0 for each parity, far more than
    the 4 that a cubic needs. The informal step is "it is a polynomial" (an Ehrhart-style claim). It would be cleaner
    to compute Σ t symbolically.
- P2, R is a single cycle: the informal billiard proof of round 2, also computed for even m ≤ 200 and odd m ≤ 201.
- Glue: the reduction R(a,i) = R_base(a-1,i) (round 1), and ClaudeGlue.lean (round 3, generic and verified in Lean).
- Together these give the Claim for all m, but only as a computer-assisted argument that Lean has not checked.

**Next (for a later deep session).**
- (1) Lean P1, branch by branch, following the `trace` output. With `iterate_run` from ClaudeGlue, prove a run lemma
  for each velocity class: under the type hypotheses, (T m)^[3k] (p,q,r) = (p+k v1, q+k v2, r+k v3). There are 4
  velocity classes and 8 type patterns. Then each leaf is a chain of `rw`s plus `omega` side conditions.
- (2) The first-return property in Lean. Along a run, the pair (q_j, r_j) avoids Y. This is the same affine argument
  as in symbolic.py and is `omega`-friendly.
- (3) P3 symbolically, for example as closed-form sums per branch (Finset.sum_range_id), then `ring` / `omega`.
- (4) P2 in Lean via the billiard (even case first).
- (5) The paper-level caveat still stands: nobody has read the MathOverflow thread or Knuth's answer 225 in a browser.
