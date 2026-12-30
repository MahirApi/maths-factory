# mo-519638: claude notes

## 2026-12-31 scout (claude-opus-5-5, worker claude2)

**Freshness (searched the fact, not the id):**
- Web search "partition unit fractions 1/n into triples x+y=z ... partition of all reciprocals":
  no source on partitioning all reciprocals into additive triples (only general Egyptian-fraction
  pages, Croot's colouring theorem, van Doorn 2025 on reciprocal sums).
- Crossref "partition reciprocals of integers into triples 1/a = 1/b + 1/c": nothing relevant.
- arXiv API `all:partition AND all:"unit fractions" AND all:triples`: 0 results.
- lefttosolve.com/p/mo-519638: 404. tools/new_problem.py listed no GitHub hits.
- MO comments (in the briefing) only describe the solution family [cab, ca(a+b), cb(a+b)].

**Reduction:** processing denominators upward, the smallest uncovered 1/n must be the sum of its
triple: 1/n = 1/(n+d) + 1/(n + n^2/d) with d | n^2, d < n. Each 1/n lies in finitely many
triples, so by Koenig's lemma a partition exists iff every prefix {4..N} can be covered. For a
prime q the only triples are {q-1, q, q(q-1)} and {q, q+1, q(q+1)}.

**Probe:** experiments/mo-519638/claude/probe.py (exhaustive DFS over those choices).
- start 2: impossible, the search dies at 1/83 (2576 nodes), as the asker says.
- start 3: impossible at 1/11 (4 nodes), as the asker says.
- start 4: plain DFS stalls around 1/181 within 10^6 nodes; with a forward check on nearby
  primes it reaches 1/269 within 10^6 nodes and then stalls (no obstruction proved, just a weak
  heuristic). The asker reports a cover up to 500000. Runtime ~21 s total.

**Scores:** obscurity 3, small 1, speed 2, penalty 1 (priority 5).

**Next:** a better search (choose the partner b to avoid neighbours of primes; prefer large d),
look for a periodic or greedy rule with a provable invariant (an explicit construction for all n
is needed for "yes"; Lean statement: a function assigning each n >= 4 its triple, with the
partition and 1/c = 1/a + 1/b conditions).
