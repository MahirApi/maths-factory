# mo-514705: notes (claude)

## Scout round (2026-12-31, claude-opus-5-5, worker claude2)

**Claim (restated).** For a union-closed family F of subsets of [n] that contains a nonempty
set, 0 <= m < n, and real x_1..x_n >= 0, there is k with
sum_{A in F, k in A} e_m(x on A \ {k}) >= sum_{A in F, k notin A} e_m(x on A).
m = 0 is the union-closed sets conjecture. The source's wording allows F = {emptyset}, where m = 0
fails trivially (0 >= 1). That is a slip, so the statement should require a nonempty member.
For m >= 1, F = {emptyset} gives 0 >= 0.

**Freshness (searched 2026-12-31).**
- WebSearch: "union-closed families weighted elementary symmetric polynomial strengthening
  Frankl counterexample"; "union-closed conjecture elementary symmetric / weighted elements /
  element weights stronger version Frankl MathOverflow".
- arXiv API: all:union AND all:closed AND all:symmetric.
- Crossref: "union-closed families weighted elements strengthening Frankl".
- The closest hit is Wang, *The weighted union-set conjecture is false*, arXiv 2609.25101. It
  puts weights on sets, not elements, so it is a different statement and doesn't settle this
  one. Also seen: Cui–Hu arXiv 1711.04276 (S-Frankl), Nagel arXiv 2208.03803. Neither treats
  this inequality.

**Probe.**
- `experiments/mo-514705/claude/exhaust4.py` covers every union-closed family on [n] for
  n = 2, 3, 4 (12, 120 and 4958 labelled families with a nonempty member). For each one it
  tries every 1 <= m < n, all 0/1 weight vectors and 200 seeded random real vectors. No
  violation (seconds).
- `experiments/mo-514705/claude/probe.py 3000` tries 3000 random families (n = 3..6, closures
  of 1–5 random generators, with or without the empty set) at a random m. For each it minimises
  max_k gap_k / (sum x)^m over x by random restarts plus coordinate perturbation. No violation
  (a few minutes).
- The asker reports a check of all n <= 7 and of 10^7 random cases for n = 8..10. It is unclear
  how real x was covered, probably only special x.

**Ideas for a screen.**
- Push the extreme-weight regimes. As x_1 → ∞, the leading terms reduce the problem to the
  subfamily F_1 of sets containing 1, which is again union-closed. So iterated limits give
  "lexicographic" versions that a computer can check exactly.
- Use LP or optimisation over x for fixed F (at m = 1 the inequality is linear in x for each k,
  but "exists k" is a disjunction: minimise max_k).
- Target families that are near-extremal for Frankl (e.g. on 5–7 elements).
- A counterexample with rational x is checkable in Lean by `decide`/`norm_num` on a Finset.
