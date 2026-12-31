# mo-504792 notes (claude family)

## 2026-12-31 scout round 1 (claude-opus-5-5, worker claude2)

**Freshness, by topic.** Searched for "non-Hamiltonian chordal graph toughness exactly 3/2" and
"chordal toughness 3/2 non-hamiltonian construction Kratsch question exactly" (WebSearch). Also
ran the arXiv API (chordal AND toughness AND hamiltonian, 20 results) and crossref
("non-hamiltonian chordal graphs toughness 3/2"). Left to Solve has no statements/mo-504792.lean
(404). Nothing settles it. What I found nearby:
- Bauer, Broersma, Veldman, DAM 99 (2000) 317-321: chordal non-traceable graphs of toughness
  (l+3m)/(2m+1), which is always > 3/2 for l >= 2 (https://ris.utwente.nl/ws/files/6708998/Bauer00not.pdf).
- arXiv 2404.15663 asks the same question for 1-planar chordal graphs, as an open problem.
  That is a stronger class, so a general chordal example does not answer it.
- Chen and Tang, arXiv 2612.16583 (2026-12-10): every 2-tough chordal graph is Hamiltonian-connected.
  The abstract says nothing about exactly 3/2.
- Kabela and Kaiser (10-tough), and Shan, arXiv 2609.05414 (3/2-tough plane triangulations, not chordal).

**Probe.** All scripts are in experiments/mo-504792/claude/.
- `gadget_search.py 6`: G(H,x,y,l,m) with identical gadgets H (chordal, n <= 6, no Hamilton x-y
  path), l = 1..3 and m = 2l+1..2l+3. No graph has toughness exactly 3/2. The script reproduces
  BBV's (l+3m)/(2m+1) for gadget M (`gadget_search.py 6 checkM`).
- The key idea is **mixed gadgets**. With l = 2, toughness >= 3/2 is equivalent to
  2 - 1.5c + sum_i (s_i - 1.5 w_i) >= 0 over all per-gadget choices. Every option of M has
  excess s - 1.5w >= 0, so the slack is 1/2. One special gadget with a single option of
  excess -1/2 (a pendant vertex) uses up the slack exactly.
- `explicit_candidate.py`: T = K_2 joined to everything. Gadget K = {x,y,w,z} with edges
  xy, xw, yw, wz, plus 4 copies of BBV's M. All x/y vertices form a clique. 30 vertices, 141 edges.
  - Chordal: True (maximum cardinality search plus a perfect elimination check on the whole graph).
  - Toughness: exactly 3/2. This is an exact enumeration: every separating S contains T,
    because a surviving T vertex sees everything, so the count splits per gadget. Witness:
    S = T + {w}, which leaves {z} and the rest, 3/2. 200000 random S showed no smaller ratio.
  - Non-Hamiltonian (BBV Theorem 3 and Remark 1 argument, checked by hand): delete t0, t1 from
    a Hamilton cycle and at most 2 paths remain, with at most 4 ends. So one of the 5 gadgets has
    no end. Its non-x/y vertices only see the gadget and T, so the cycle crosses that gadget as
    a Hamilton x-y path. K has none, because z is pendant at w. M has none either: a and b both
    have degree 2, so both would need p as a neighbour, but p is an end of the path.
  - `explicit_candidate.py ham` runs an exhaustive backtracking Hamilton-cycle search as an
    independent check. It had NOT finished when this round ended, so no result is recorded.
    `gadget_search.py 7` (7-vertex identical gadgets) had not finished either. A faster
    independent check is a subset DP restricted by the gadget structure, which would be worth
    doing next. Non-Hamiltonicity currently rests on the hand argument above.
- Other leads this round: mo-506281 (primitive weird numbers divisible by an odd cube) already has
  a Left to Solve proof (proofs/mo-506281.lean, 43 KB), so it was dropped. mo-504554 has
  exhaustive checks up to n <= 60 by the asker, and a proof would need the structure of vanishing
  sums of roots of unity, so it was skipped. mo-504604, Conjecture A, looks provable informally:
  the phi_d(f,g) are pairwise coprime because the root ratio alpha/beta has exact order d. But it
  needs heavy Lean, so it was skipped. The remaining leads were vague or asked for references.

**Status.** This is an informal argument backed by computation. It is NOT verified in Lean.
Lean would need definitions of chordal graph and toughness (not in Mathlib) and a structured
proof. `decide` over 2^30 sets is infeasible. The structure makes that proof feasible: toughness
splits per gadget, and non-Hamiltonicity follows from the counting argument above.

**Next.** Write Statement.lean: `∃ n, ∃ G : SimpleGraph (Fin n), chordal ∧ toughness = 3/2 ∧
¬ G.IsHamiltonian`, with chordal as "no induced cycle of length >= 4" and toughness as min over S
with >= 2 components of G - S. Keep those definitions literal. Then formalize the 30-vertex
witness, or look for a smaller one, perhaps with a smaller gadget in place of M whose options all
have excess >= 0.
