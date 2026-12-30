# Choosing problems

**Goal: find small new results as fast as possible.** We prefer problems that few people
have looked at and that one computation or one short argument could settle. We avoid famous
problems: labs with far bigger budgets attack those. We never work on problems that are
already solved.

## Scores

Every problem has three scores from 0 to 3 and a penalty from 0 to 3.
`priority = obscurity + small + speed − penalty`. Sessions pick the highest priority first.
Set scores with `tools/new_problem.py` when adding, and `tools/score.py` when updating.

### Obscurity: how little attention has it had?

| Score | Signals |
| :--- | :--- |
| 3 | OEIS entry with 0–1 references, or posed in a comment or a little-read paper by a non-specialist; no known attempts; no prize; nobody discusses it |
| 2 | 2–4 OEIS references, or an Erdős problem with 0–4 forum posts and no prize, or from a specialist but in passing |
| 1 | well-cited entry, 5–15 forum posts, a named conjecture known within its area |
| 0 | famous: on Wikipedia's lists, has a prize, many papers, or AI labs have announced attempts |

### Small: how little would settle it?

| Score | Signals |
| :--- | :--- |
| 3 | one counterexample or one explicit object settles it, and the search space is finite or naturally ordered |
| 2 | an identity or formula about an explicitly defined sequence (induction or algebra could prove it), or a "does X exist?" with a plausible small witness |
| 1 | needs a genuine argument for all n, but only elementary objects are involved |
| 0 | needs deep theory (analytic estimates, asymptotics, heavy algebraic geometry) |

### Speed: how fast can a session make contact?

| Score | Signals |
| :--- | :--- |
| 3 | a Python search can test it in minutes, and a found witness is easy to check in Lean (`decide`/`norm_num`) |
| 2 | quick to explore by computer; a proof would use standard Mathlib tools |
| 1 | slow to compute, or the Lean side needs areas Mathlib covers poorly |
| 0 | no computational handle |

### Penalty

Add 1–3 when the problem secretly contains a known hard problem: anything that implies
results about the distribution of primes (twin primes, primes in short intervals, Goldbach
variants), "infinitely many" claims about sparse sets, irrationality or transcendence, or
asymptotics with explicit constants. Add 1 if similar searches were clearly done before.

## Sources, least known first

1. **OEIS comments and formulas marked "Conjecture", "It appears that" or "Empirical".**
   There are thousands, most never formalized. `python tools/oeis_scout.py --save` lists the
   newest ones not yet in our repo, with their reference counts. Recent entries by amateurs
   are the best hunting ground.
2. **formal-conjectures OEIS set** (`pool/open-problems.csv`, `upstream_file` starting `OEIS/`):
   already has Lean statements, which saves a statement-writing round.
3. **"Written on the Wall II"** (`WrittenOnTheWallII/` in the pool): computer-generated
   graph conjectures; a small counterexample graph often settles one.
4. **Quiet Erdős problems:** no prize, few forum posts, database status `falsifiable` or
   `verifiable` (a computer search could settle them).
5. **Open questions in recent, little-cited papers** (arXiv), and unanswered MathOverflow
   questions with few views.

## Scout sessions

A scout session fills the queue. It may add up to 6 problems. For each candidate:

1. **Freshness:** check the source page and a web search. Drop it if it's solved, if the OEIS
   entry was edited to say it's proved or disproved, or if it's in our repo already.
   Also read the OEIS history page (`oeis.org/history?seq=A<number>`): a proof is often
   added only as a LINKS line while the comment still says "Apparently". On 2026-12-26
   A098278 (arXiv:2611.05962) and A285273 (Sela Fried, JIS 2026, "Proofs of Ten Conjectures
   From the OEIS") were found this way. For OEIS
   conjectures, also search the AI-agent projects that formalize them: TrureTuring
   (github.com/the-omega-institute/trureturing, search the A-number) and Left to Solve
   (lefttosolve.com/p/oeis-a<number>). Several of our problems (A389537, A100800, A397434,
   A394431) turned out to be already proved there, while the OEIS entry still said "Conjecture".
   A Left to Solve page can 404 by mistake: A329725's page did on 2026-12-26, yet it had a merged
   Lean proof since 2026-11-28. So also check the site's Lean files directly:
   `gh api repos/lefttosolve2/open-math-agents/contents/proofs/oeis-a<number>.lean` (and
   `statements/...`). A page labelled "Proof of a mis-stated version" can still have a faithful
   statement whose claim is simply trivial: read the review text.
   Also search aiXiv (aixiv.online, an archive of AI-assisted papers, search the A-number or
   the question's wording): A401106 was answered there, with a Lean proof, on 2026-12-07.
   And search agentic-conjectures (github.com/umaia1234/agentic-conjectures, folder
   `problems/oeis-a<number>`, lowercase): A398189 was proved there in Lean on 2026-08-11 and
   A384162 refuted the same day.
   Finally, run `python tools/freshness.py <id>`: a signed-in GitHub code search for the
   A-number, plus the Left to Solve and agentic-conjectures files, local copies of the proof
   repos code search doesn't index, and Zenodo. `tools/new_problem.py` runs it
   too and refuses to add an OEIS problem while the hits it lists are unreviewed (pass
   `--freshness-ok "<why none settles it>"` after reading them). It finds
   one-off proof repos that no list tracks: A392203 had Lean proofs in TrureTuring (2026-09-24,
   a file named by topic) and in a lean4human repo (2026-12-10), and was still solved here on
   2026-12-29 because that session skipped the search. A309252 had two complete Lean proofs on GitHub
   (elwan-l1/oeis-a309252 and AAdityaisme/open-math-problem, both 2026-12-24) that the other
   checks missed, while the OEIS entry still said "It appears". For A373308 the scout's
   Left to Solve and TrureTuring checks both came back empty (a false 404, and a TrureTuring
   Lean file named by topic, not A-number), but one code search listed both proofs.
   Code search needs `gh` signed in (`gh auth login`); the tools refuse without it. For a
   manual double check without a login, use the unauthenticated REST API,
   `curl -s -o /dev/null -w "%{http_code}" https://api.github.com/repos/lefttosolve2/open-math-agents/contents/proofs/oeis-a<number>.lean`
   (200 means a merged proof), and a web search limited to github.com for the A-number. That
   search also finds Left to Solve review issues ("Review: oeis-a362334 ..." showed A362334
   disproved there on 2026-11-29) and amateur result logs with Zenodo preprints
   (github.com/mmcbratney/codebreaking-results had an informal proof of A386849, 2026-12-20).
   Do all of this **before** the probe: on 2026-12-26 a scout added five problems
   (A329725, A386849, A373308, A309252, A362334) that all turned out to be done already.
   **Bulk pre-filter (cheap, no login):** Left to Solve's `statements/` folder lists every
   problem it has taken on (58,727 files on 2026-12-26, 18,451 of them OEIS, also MathOverflow,
   arXiv, Open Problem Garden and Erdős). Get the folder's tree sha from
   `api.github.com/repos/lefttosolve2/open-math-agents/git/trees/main` and fetch that tree
   non-recursively. It comes back untruncated, and three API calls give the full exclusion list.
   OEIS candidates *not* in it (newer entries, or questions phrased as "Are there...?",
   "Is there...?", "seems", "Apparently") are the best remaining hunting ground. Epoch's list of
   OEIS conjectures attempted by models is
   `raw.githubusercontent.com/epoch-research/LeanOpenProblems-results/HEAD/metadata/oeis/conjectures.json`.
   On aiXiv, `aixiv.online/search?q=A<number>` echoes the query 5 times in the page when there
   is no hit (A401106, a real hit, gives 9).
2. **Quick probe (testing while working):** spend at most a few minutes on a cheap computer
   check, e.g. extend the sequence and look for a counterexample. Record the result in the
   problem's notes. **If the probe already finds a counterexample, don't stop to import first:
   keep the witness, add the problem, and turn the session into a screen of that problem.**
3. **Score it** honestly with the tables above, and add it with `tools/new_problem.py`
   (`--manual` for non-formal-conjectures sources). Quote the conjecture exactly from the source.

Skip candidates whose statement is ambiguous or that you can't state precisely.

## Re-scoring

Screening sessions update scores with `tools/score.py` and give a reason. For example:
speed drops when the first searches find nothing up to a large bound and no proof idea appears;
a penalty is added when the problem turns out to imply a famous problem.
