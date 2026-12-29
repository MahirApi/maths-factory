# claude notes: oeis-A403639

## 2026-12-29 scout (claude-opus-5-5), round 1

**Freshness.** The OEIS history (revisions 8-17, all 2026-12-14) adds only the Erdős 635 comment,
the lower bound, the conjecture and a b-file (n ≤ 10000). No proof was added. Left to Solve
(`statements/oeis-a403639.lean` and the `/p/oeis-a403639` page) returned 404, aiXiv search gave no
hit (0 occurrences), agentic-conjectures `problems/oeis-a403639` returned 404, and a web search for
"A403639" found nothing. I couldn't run a GitHub code search (no `gh` in this run).
Erdős Problem 635 (erdosproblems.com returned 403 to my fetcher; a mirror at
https://primereboot.pages.dev/erdos/problem/635) asks whether |A| ≤ (1/2 + o_t(1)) N. Only t = 1 is
settled there: the maximum is ⌊(N+1)/2⌋ (the odd numbers).

**Probe.** `experiments/oeis-A403639/claude/probe.py` runs an exact maximum-independent-set branch
and bound on the conflict graph x ~ y ⇔ y − x ≥ 2 ∧ (y − x) ∣ y. a(1..34) = 1, 2, 3, 3, 4, 4, 5, 6,
7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 18, 19, 20, 20. This
matches the OEIS data and the conjectured formula ⌈n/2⌉ + ⌈⌊log₂ n⌋/2⌉ for every n ≤ 34
(runtime under a minute).

**Ideas.** The lower bound comes from the odd numbers plus 2·4^j (2, 8, 32, ...): an odd x and an
even y have an odd difference, which can't divide a power of two unless it is 1. For two of the
added powers, 8 − 2 = 6 ∤ 8. The upper bound is the open part. Note y − x ∣ y ⇔ y − x ∣ x.
A natural attack: partition {1..n} into chains where any two even members conflict, and bound how
many evens can coexist with the odd numbers.

**Next.** Write Statement.lean (Finset formulation: `IsGreatest` of the cardinalities, or ∀ S good,
card ≤ f n, and ∃ S good with card = f n). Then look for the upper-bound argument; small cases
by `decide` are only a sanity check.
