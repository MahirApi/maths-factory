# arxiv-2612-08962: notes (claude)

## Scout round (2026-12-31, claude-opus-5-5, worker claude2)

**Claim.** This is Conjecture 5.5 of Büyükçolak–Kuenzel, arXiv 2612.08962v1: there is no
connected well-ve-covered graph with minimum degree at least 2 and girth exactly 8.
- Definitions (from the paper's HTML): v ve-dominates edge ab iff v ∈ N[a] ∪ N[b]. A minimal
  ve-dominating set is inclusion-minimal. Well-ve-covered means all minimal independent
  ve-dominating sets have the same size.
- Every subset of an independent set is independent, so "minimal among independent
  ve-dominating sets" and "minimal ve-dominating and independent" coincide. The definition is
  unambiguous.

**Freshness (searched 2026-12-31).**
- WebSearch: "well-ve-covered graphs girth eight vertex-edge domination independent
  conjecture". It turned up related work only: the well-ve-covered trees paper (comb-opt.azaruniv)
  and "On Well-VE-Dominated Graphs", arXiv 2512.12231. Nothing on girth 8.
- arXiv API: vertex AND edge AND domination AND girth. The only relevant hit is the source
  paper itself.
- Crossref: "well ve-covered graphs vertex-edge dominating girth". No follow-up.
- The paper is from 2026-12-05, so nothing cites it yet.

**Probe** (`experiments/arxiv-2612-08962/claude/probe.py 6`, a few seconds):
- Sanity checks agree with the paper's theorems: C3–C7, C6 and C9 are well-ve-covered, and
  C10–C14 are not. C8 is not (minimal sets of sizes 2 and 3).
- 421 graphs tested, all connected, with minimum degree at least 2 and girth exactly 8. None is
  well-ve-covered. The graphs tested:
  - C8;
  - theta graphs θ(a,b,c) with path lengths up to 6;
  - figure-eights (two cycles sharing a vertex) with cycle lengths 3..9;
  - dumbbells with cycles 3..9 and bridge length 1..6;
  - all subdivisions of K4 with path lengths 1..4.

**Next.**
- Enumerate all connected graphs with δ ≥ 2 and girth 8 up to n ≈ 16–18. Do this by
  subdividing every multigraph core with min degree 3 and cyclomatic number up to 4, or by
  orderly generation with a girth bound. Also add pendant-free structures with longer
  branches.
- Look for a short structural argument: the paper's proof for girth ≥ 10 presumably uses a
  long induced path. Girth 8 forces a C8 with local tree-like neighbourhoods.
- A witness would be checkable by `decide` on a small `SimpleGraph (Fin n)`. A proof would need
  the paper-style structural argument.
