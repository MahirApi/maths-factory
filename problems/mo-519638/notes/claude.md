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

## 2026-12-31 screen round 1 (claude-opus-5-5, worker claude2, blind)

**Freshness:** WebFetch of the MO page and of api.stackexchange.com both refused by the tool
("unable to fetch"), so the thread's current answers/comments are UNCHECKED. A web search
("harmonic series" partitioned additive triples 1/4 mathoverflow) found no thread or paper. The
separate paper search (in the briefing) found nothing settling it: GitHub PR
https://github.com/lefttosolve2/open-math-agents/pull/302830 poses it as open (with second-hand
SAT checks: start 4 coverable to N = 40000), and the Pythagorean analogue (MO 516514) is also
listed open. Literature on x+y=z packings of {1..n} (Guy, Nowakowski, Martin; OEIS A002849) is
about integers, not reciprocals. Verdict: not found, but the MO thread itself is unread.

**Statement:** wrote `MathsFactory/Mo519638/Statement.lean` (draft, builds). It states the
partition on the denominators: there is `P : Set (Finset ℕ)` with every block `{a, b, c}`,
`a ≠ b`, `1/a + 1/b = 1/c` in ℚ, all elements ≥ 4, and every n ≥ 4 in exactly one block.
(1/n ↦ n is injective, so this is the same as partitioning {1/n : n ≥ 4}.) `a ≠ b` is needed
since 1/2k + 1/2k = 1/k; c ≠ a, b is automatic. A reviewer should check the `∃!` cover clause.

**Computation:** `experiments/mo-519638/claude/search3.py` (DFS on the smallest uncovered c, with
all triples through each y ≤ N precomputed, and forward checking that every affected y ≤ N
still has a free triple). Sanity: start 2 is impossible (138 nodes; the forward check sees the
1/83 obstruction already at 81). For start 4 to N = 3000:
- order 'small' (d = 1 first): stalls, deepest 281 after 2·10^6 nodes (107 s);
- order 'big': deepest 197 after 2·10^6 nodes (243 s);
- order 'frag' (fewest affected numbers left with a single triple): deepest 497 after
  10^6 nodes (273 s).
No obstruction was found: these are thrashing limits, not proofs. (search2.py was the same idea
without precomputation; too slow, it was stopped at the time limit with no output.)

**Thinking (informal):** a 'yes' needs an explicit infinite rule. The pieces:
- each prime p ≥ 5 must use {p-1, p, p(p-1)} or {p, p+1, p(p+1)}, so it eats an even neighbour
  and a pronic number (these pronics are distinct for distinct primes);
- the scaled family k{2, 3, 6} (1/2k = 1/3k + 1/6k) alone can't tile: in the (v2, v3) lattice
  it is the tromino {(1,0), (0,1), (1,1)}, and the quadrant minus the origin can't be tiled by it
  ((1,0) forces the tile at (0,0), then (2,0) forces a tile that reuses (1,1));
- "pair n with n+1, b = n(n+1)" fails whenever a run of free numbers before a used pronic has
  odd length and the stray element is prime.
I see no short invariant that makes a greedy rule provably never get stuck. 'No' needs a finite
obstruction, and the asker reports a cover of 4..500000, so that is unlikely to be cheap.

**Assessment:** not a quick result: re-scored speed 1, penalty 2 (priority 5 -> 3).
Recommend `too-hard` unless the MO thread turns out to have an answer.

**Next to try (if anyone returns):** read the MO thread in a browser; a SAT/exact-cover solver
(not available in stdlib) to see the structure of covers; look for a rule of the form "c is
paired by d = f(c mod M)", with primes handled by p ± 1, and test it to 10^6.
