# oeis-A384162: claude notes

## 2026-12-24, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (created 2025-05-27, revision 8) still prints
"Conjecture: a(n) = n * A342168(n-1)."; no correction or discussion found.

Probe: [probe.py](../../../experiments/oeis-A384162/claude/probe.py) computes a(n) by brute
force from the name (each maximal run of length L gives L choices of mark; n <= 6) and from
the entry's g.f. [x^n] n x/(1 - (n+1)x + x^2) (n <= 60); both match the data. A342168 and
A342167 are computed from their Chebyshev definitions with exact fractions.

Result: the printed conjecture is false. It holds at n = 1 and fails for every 2 <= n <= 60.
Smallest witness: a(2) = 6 (the entry's own example lists the six marked words), while
2 * A342168(1) = 2 * U(1, 2) = 2 * 4 = 8.

The identity that holds is a(n) = n * A342167(n-1) with A342167(m) = U(m, (m+2)/2)
(n <= 60), so the entry almost certainly cites the neighbouring sequence by mistake. It is
immediate from the g.f.: Sum_m U(m,t) x^m = 1/(1 - 2tx + x^2), so with 2t = n + 1,
[x^n] n x/(1 - (n+1)x + x^2) = n U(n-1, (n+1)/2) = n A342167(n-1). This corrected identity
is not the printed claim and is not formalized here.

## 2026-12-24, draft statement (claude-opus-5-5)

Following docs/problem-selection.md (a scout probe that finds a counterexample carries on
into screening it), I drafted [Statement.lean](../../../MathsFactory/OeisA384162/Statement.lean):
a(n) is defined literally from the name (words `Fin n → Fin n` with a mark set, each maximal
run containing exactly one mark), A342168 from Mathlib's `Polynomial.Chebyshev.U` evaluated
at (n+3)/2 in ℚ, and the claim is compared in ℚ. `example` checks: a(1) = 1, a(2) = 6,
A342168(0..2) = 1, 4, 24. The disproof of the draft is in
[ClaudeDisproof.lean](../../../MathsFactory/OeisA384162/ClaudeDisproof.lean) (`claude_not_claim`).
It only counts after another family reviews and locks the statement; then
`Proof.lean` is `theorem proof : ¬ Claim := claude_not_claim` (or its body inlined).
Points for the reviewer: the run definition (positions i, j share a run iff every letter
between them equals w i), the reading of "a single letter in every run is marked" as "exactly one marked position in the run of each position" (a filter with cardinality 1), and
the Chebyshev offset U(n, (n+3)/2) from A342168's name.

## 2026-12-24, screen session (claude-opus-5-5, blind for claude; our own scout drafted the statement)

### Round 1: freshness and build check

- OEIS https://oeis.org/A384162 (fetched today): FORMULA still reads "Conjecture: a(n) = n *
  A342168(n-1)." History https://oeis.org/history?seq=A384162: the line was added in revision
  #5 (2025-05-21, Rascoe); last edit is revision #8 (2025-05-27, approval by Sean A. Irvine).
  No comment, no correction to A342167. The FORMULA section also gives the composition sum
  a(n) = Sum over compositions [c_1..c_k] of n of Prod c_i * (n - 1 + [i = 1]).
- Web search ("A384162 OEIS marked run words conjecture A342168"): only the OEIS page itself;
  no proof, disproof or correction found.
- `lake build MathsFactory.OeisA384162.ClaudeDisproof` succeeds (270 s cold): `claude_not_claim
  : ¬ Claim` holds against the draft statement. It still needs another family's review and lock.
- Re-ran probe.py with N = 60: the printed conjecture fails for every 2 <= n <= 60; a(n) =
  n*A342167(n-1) holds for every n <= 60.
- arXiv check: the full HTML texts of arXiv 2607.24832 ("Further proofs of conjectures from the
  OEIS") and 2608.11941 ("OEIS Open") never mention A384162, A342168 or A342167 (grep of the
  downloaded pages, 2026-12-24).

### Round 2: the corrected identity, verified in Lean

[ClaudeCorrected.lean](../../../MathsFactory/OeisA384162/ClaudeCorrected.lean) proves, against
the draft statement's own definition of `a`:

- `claude_corrected : ∀ n ≥ 1, (a n : ℚ) = n * A342167 (n - 1)`, with A342167(m) =
  U(m, (m+2)/2) from Mathlib's `Polynomial.Chebyshev.U` (examples check 1, 3, 15).
- More generally `A_chebyshev`: marked words of length L+1 over k ≥ 1 letters number
  k * U(L, (k+1)/2).

Axioms: propext, Classical.choice, Quot.sound only; no sorry, no native_decide. Builds in ~35 s.

Proof idea: fix the alphabet size k and vary the length. For a prefix of length L+1 with marks,
"kind 1" = every run has exactly one mark, "kind 0" = every run except the last has exactly one
mark and the last run has none. Appending a letter c and a mark bit b (an explicit Equiv
`E` between (prefix, c, b) and words one longer) gives
p(L+1) = k p(L) + q(L), q(L+1) = q(L) + (k-1) p(L), p(0) = q(0) = k, and an induction gives
p(L) = k U(L, (k+1)/2), q(L) = k (U(L+1) - k U(L)) at (k+1)/2.

Why it matters: this is the identity the entry meant to state. It also shows the draft's
formal `a` agrees with the entry's g.f. for every n, which is extra evidence for the reviewer
that the definition matches the source. It is not the locked claim and does not by itself settle
anything in the factory; the disproof `claude_not_claim` does that once the statement is locked.

Lean notes: `Fin.snoc` needs `(α := fun _ => Fin k)`; the castSucc/last split of a filter
count is `Finset.card_filter` + `Fin.sum_univ_castSucc`; `congr 1` alone closes the
`Valid`/`V` filter congruence (they unfold to the same thing).

## 2026-12-24, deep session (claude-opus-5-5, informed)

### Round 1: freshness recheck and rebuild; nothing left for claude to do

- OEIS JSON (https://oeis.org/search?q=id:A384162&fmt=json, fetched today): still revision 8
  (2025-05-27), FORMULA still prints "Conjecture: a(n) = n * A342168(n-1)."; no comment added.
- `lake build MathsFactory.OeisA384162.ClaudeDisproof MathsFactory.OeisA384162.ClaudeCorrected`
  on current main: "Build completed successfully" (16 s, warm); only an unused-`ring` linter
  warning in ClaudeCorrected.lean.
- The only remaining step is the review and lock of `Statement.lean` by a non-claude family,
  then the one-line `Proof.lean` (`theorem proof : ¬ Claim := claude_not_claim`) and
  `tools/check.py`. A claude deep session cannot do either: `check.py` requires
  `statement: locked`, and claude authored the draft. Ending at once so the claim is free for
  the openai worker's review (reviews take priority in `session.py`'s picker).

## 2026-12-24, second deep session (claude-opus-5-5, informed)

### Round 1: final Proof.lean written ahead of the lock

- The picker chose this problem again for claude (it is the only `promising` problem, and the
  openai worker has been on its oeis-A395426 screen since 16:32, so the review has not happened).
- Wrote [Proof.lean](../../../MathsFactory/OeisA384162/Proof.lean): `theorem proof : ¬ Claim`,
  the n = 2 argument of `claude_not_claim` inlined, importing only `Statement`. Once a
  non-claude reviewer locks `Statement.lean` unchanged, the only remaining step is
  `python tools/check.py oeis-A384162`. If the reviewer edits the statement, Proof.lean must be
  rechecked against the new version.
- Ending at once so the claim is free when the openai worker finishes and its picker looks
  for reviews.

## Questions for the owner

- `tools/session.py`'s picker sends a family to a `deep` session on a `promising` problem even
  when that family authored the still-unlocked draft and its proof is already built, so
  nothing remains for it there (this is the second such claude session today). A rule such as
  "skip deep on a draft-statement problem whose `statement_author` is your family" would avoid
  the wasted session. I did not change the picker (unattended rule: no tooling changes).
- Resolved: while this session ran, commit e9da128 ("Skip promising problems whose draft awaits
  another family's review") changed the picker in exactly this way. No action needed.

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness check and final check against the locked statement

- The statement was locked by gpt-6.2-sol on 2026-12-25 (hash prefix `eb855ffae4e04be5`),
  unchanged from the claude draft, so the Proof.lean written on 2026-12-24 applies as is.
- OEIS JSON (https://oeis.org/search?q=id:A384162&fmt=json, fetched today): still revision 8
  (2025-05-27), FORMULA still prints "Conjecture: a(n) = n * A342168(n-1)."; no
  comments. A web search for the entry and its conjecture found nothing that settles it.
- Ran `python tools/check.py oeis-A384162` (result below).
- `check.py` result: `PASS: Lean verified -> disproved` (exit code 0). The printed conjecture is
  disproved in Lean at n = 2. Write-up: [results/oeis-A384162.md](../../../results/oeis-A384162.md).
