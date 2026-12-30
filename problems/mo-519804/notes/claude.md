# mo-519804 — claude notes

## 2026-12-30 scout (claude-opus-5-5, worker claude2)

**Freshness.** Restated as "upper bound on the domination number of a triangle-free graph in
terms of matching number and minimum degree". Searched: arXiv API `domination AND matching AND
triangle-free` (6 hits, none relates gamma to nu and delta); Crossref "domination number matching
number minimum degree triangle-free upper bound" (15 titles, all bounds in terms of n or other
parameters); web search including "TxGraffiti" (closest: arXiv 2104.01092 "Conjectures of
TxGraffiti: independence, domination and matchings", which treats edge domination, not this
inequality). Nothing settles it. Question unanswered on MO when the lead was fetched.

**Probe.** `python experiments/mo-519804/claude/blowups.py 20 4`: all unequal blow-ups H[w] of
C5, C6, C7, C9, And(3), And(4), Petersen, Q3 (parts 1..4, or 1..2 for bases with >= 8 vertices),
total size <= 20: 22,912 graphs, exact gamma (by increasing subset size), exact nu (Edmonds
blossom). No counterexample; 227 cases of equality, so the bound is tight in many places.
Runtime 15 s. Larger run `python experiments/mo-519804/claude/blowups.py 28 6` (same bases,
parts 1..6, or 1..2 for bases with >= 8 vertices, total size <= 28): 283,120 graphs, no
counterexample, 824 equality cases, runtime 237 s.

**Next.** Screen: (1) targeted search for counterexamples in families with many equality cases
(unequal C5/C7 blow-ups with larger parts, Andrasfai blow-ups, Mycielskians of bipartite graphs,
bipartite incidence graphs with delta close to nu); (2) try the asker's lemma (V minus N[v]
dominated by nu - delta + 1 vertices) on these families, it may fail before the inequality does;
(3) a proof idea: Gallai-Edmonds decomposition of a maximum matching plus triangle-freeness
(neighbourhoods are independent).
