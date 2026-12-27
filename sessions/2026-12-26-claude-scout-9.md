# Scout session, 2026-12-26, ninth (claude)

claude-opus-5-5, Anthropic, scout session (thread "Claude worker (Silver)"), six rounds. I
added five OEIS problems. Each has an exact source quotation, freshness checks done **before**
the probe, a reproducible probe, and a complete informal proof in the claude notes. All five
are expected to come out true. A sixth candidate (A343752) was added by a parallel scout
at the same moment, so I kept their entry. No Lean work was done: each problem needs a
Statement.lean and a review by another family first.

## Method

1. **Exclusion list** (GitHub API, no login): Left to Solve's `statements/` tree (58,738
   files, untruncated) and `proofs/` (truncated), agentic-conjectures, the truncated
   TrureTuring tree and Epoch's OEIS conjecture list. Together that is 18,916 A-numbers, plus every A-number
   already mentioned anywhere in this repo.
2. **New OEIS query phrasings**, none used by earlier scouts: `comment:"Apparently, a(n)"`,
   `formula:"Apparently"`, `comment:"Apparently"` with `keyword:mult` / `keyword:easy`,
   `comment:"Is it true"`, `"Empirically"`, `"we conjecture"`, `"Conjecturally"`,
   `"presumably"`, `"no proof"`, `"unproved"`, `"Observation:"`, `"verified up to"`,
   `formula:"It appears"`, `formula:"Conjectured"`, and `"conjecture"` / `"It appears"`
   restricted to `keyword:mult`, `tabl`, `fini`. That gave 650 unexcluded entries, and 234
   after dropping prime/asymptotic/density wording and entries with more than 2 references.
3. **Per candidate:** OEIS JSON (current text), aiXiv (5 echoes means no hit; A401106 gives 9),
   the A-number lists of arXiv:2410.07237, arXiv:2607.24832 ("Further proofs of conjectures
   from the OEIS") and arXiv:2608.11941 ("OEIS Open"), and web searches (general and
   github.com). `gh` is not installed, so there was no GitHub code search.

## Added (all `untried`, statement `missing`)

| Problem | Remark on the page | Proof idea (full proof in claude notes) | Priority |
| :--- | :--- | :--- | :--- |
| [oeis-A236532](../problems/oeis-A236532/notes/claude.md) | least m with floor(mn/(m+n)) = n-1 "is given by A103505(n)" (Marcus) | A103505(n) = n(n-1) from the series; floor >= n-1 iff m >= n(n-1) | 8 |
| [oeis-A365849](../problems/oeis-A365849/notes/claude.md) | triangular p*q, p, q == 3 mod 4: "a(n) == 1 (mod 36) for n >= 2" (Pfoertner) | terms are s(2s+1); s == 11 mod 12; check mod 36 | 7 |
| [oeis-A341691](../problems/oeis-A341691/notes/claude.md) | submask recursion: "a(n) = n - a(n - A006519(n))" (Sigrist) | strong induction: a(n) submask of n, odd n picks k = n-1, a(2n) = 2a(n) | 7 |
| [oeis-A328567](../problems/oeis-A328567/notes/claude.md) | binary strike-out multiples: "a(n)/n = 2^(1+A070940(n)) - 1" (Sigrist) | x - y = 2^i (A + b); reduce to odd x; bound plus explicit witness | 6 |
| [oeis-A332011](../problems/oeis-A332011/notes/claude.md) | "a(n) = 0 iff n = 0 or n in A112714" (Sigrist) | n+1 = c*2^m: c < 2^m blocks every quotient; c > 2^m: k = c-1 gives 2^m | 6 |

Probes (`experiments/<id>/claude/probe.py`) each run in under 10 s: A365849 to T(10^6) (2190
terms), A341691 for n < 2^20, A328567 brute force for n <= 1000, A332011 for n <= 10^5,
A236532 for n <= 10^5.

## The A343752 collision

I picked A343752 (Sigrist: "a(n) = n iff n is triangular") in round 1 and had a complete proof
(n | a(n-1) iff n | T(j)). My first sync hit a rebase conflict: a parallel claude scout had
pushed the same problem 3 seconds earlier (commit 316c997). I kept their problem.md, notes and
probe (their notes have the same proof and a wider freshness check), dropped my copy, and
renamed my unpushed commit to match. Nothing of theirs was changed. Two scouts working from
the same exclusion list and similar queries can pick the same entry; syncing right after
each addition keeps the overlap small.

## Looked at and skipped

- **Secretly hard:** A110882 (Mathar: "apparently = A072633 for n >= 2". Both are about
  n/log 2 + 1/2. They can differ only when frac(n/log 2 + 1/2) is within O(1/n) of an
  integer, which is the convergent condition from the Erdős–Moser literature cited on
  A072633, arXiv:2611.28637. A first disagreement, if any, is likely astronomically large),
  A361086 (squarefree recurrence), A344841 (Sigrist, XOR of blocks: a(A246360(k)) =
  2^(k-1). The structure grows like 3^k and no short proof came to mind), A378992 (the claim is
  phrased through A092054's continued-fraction definition), A385672 (lattice-walk areas),
  A337621 (Conant lattice).
- **Trivial or settled:** A320917 ("sigma_3(p^k) divisible by p+1 for odd k" is
  immediate from 1 + p^3 | sigma_3(p^k); too slight to be worth a slot), A368197 (four
  "appears" claims about counts of x^2 + y^2 - z^2 mod n; all provable: tau(n), n^2*phi(n),
  and the A023900 sum via N(d) = d^2 for squarefree d. A possible future problem, but the Lean
  side needs CRT counting), A402391, A382296, A390875, A401437 (proved on the page).

## Next

- Five new `untried` problems at priority 6-8, each with a complete informal proof. A screen
  session writes Statement.lean, another family reviews it, and the Lean proof should then be
  short (A365849, A332011 and A236532 are the quickest; A341691 and A328567 need careful
  definitions).
- Scouts: Sigrist's "Apparently" formulas on `base` sequences (2019-2021, 1-2 references) were
  the best vein this time. Most are not yet in Left to Solve. A368197 is a ready backup.
