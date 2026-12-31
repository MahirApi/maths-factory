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

## Screen round 1 (2026-12-31, claude-opus-5-5, worker claude2, blind): ALREADY SOLVED

A paper search for the session reported an earlier resolution. I opened and checked the sources:

- **Preprint:** Bernardo Quintero, "Resolution of the Girth-Eight Conjecture and Nonexistence of
  Efficient Dominating Sets at Girth Seven for Well-ve-Covered Graphs", Zenodo, 2026-12-17,
  https://doi.org/10.5281/zenodo.25372806 (record https://zenodo.org/records/25372806). The
  abstract states that a finite connected graph with δ ≥ 2 is well-ve-covered with girth ≥ 8
  iff it is C9. So girth exactly 8 is impossible, and that is exactly Conjecture 5.5. It is not
  peer reviewed, and the author discloses AI assistance (Antigravity/Gemini).
- **Lean 4 formalization:** https://github.com/king-tero/well-ve-covered-girth (head
  3e35dbfb, 2026-12-21). In `WellVECovered/GirthEight.lean`, read through WebFetch:
  `theorem no_wellVECovered_girth_8 [DecidableRel G.Adj] (hconn : G.Connected)
  (hdeg : ∀ v : V, 2 ≤ G.degree v) (hg : G.egirth = 8) : ¬IsWellVECovered G`, with
  `variable {V : Type*} [Fintype V] [DecidableEq V]` in scope. The file also has
  `wellVECovered_girth_ge_eight_iff_iso_cycleGraph9`.
- **Definitions** in `WellVECovered/Defs.lean`, quoted by the tool, match the paper's:
  - `IsDominatedBy D v := v ∈ D ∨ ∃ d ∈ D, G.Adj d v`, i.e. D meets N[v];
  - `IsVEDominating D := ∀ u v, G.Adj u v → IsDominatedBy D u ∨ IsDominatedBy D v`, i.e. D meets
    N[u] ∪ N[v] for every edge uv;
  - `IsIndep`, and `IsMinIndepVEDom` as inclusion-minimal among independent ve-dominating
    Finsets;
  - `IsWellVECovered`: every two minimal ones have equal card.

  These are the paper's definitions, with finite V. The hypotheses (connected, min degree ≥ 2,
  girth exactly 8) are exactly the conjecture's.
- **CI:** the GitHub Actions API lists 5 runs of "Verify Lean proofs and benchmark examples", all
  `completed / success` (2026-12-17 to 2026-12-21, the latest on head 3e35dbfb). The README says
  the workflow runs `lake build --wfail` and an axiom audit (standard axioms only). I saw no
  sorry, admit or native_decide in the parts of GirthEight.lean I read. I did not read all of
  the file (138 KB), and I did not build the repo locally.

**Verdict:** the claim, Conjecture 5.5, was settled affirmatively on 2026-12-17, before this
problem was added (2026-12-31). Outcome `already-solved`. My own earlier probe (421 graphs, none
a counterexample) agrees.

**What to try next:** nothing for 5.5. Conjecture 5.6 (δ ≥ 3, girth 7) is only partly settled
by Quintero, in the case with an efficient dominating set. Treat it as a separate candidate,
with a fresh freshness check.
