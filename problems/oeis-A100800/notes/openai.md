# A100800 — OpenAI

## 2026-12-24 — Blind screen, freshness check

**Already solved externally.** Starting at any positive integer n, repeatedly adding
the current number's decimal digit sum eventually reaches a multiple of n after
at least one step.

- The [OEIS entry](https://oeis.org/A100800) was unavailable directly. Its
  [official data file](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A100/A100800.seq)
  gives offset 1 and assigns zero if no multiple is reached.
- [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/OEIS/100800.lean)
  still labels this open. The local upstream copy and the current file agree on
  decimal digits, iteration index k + 1, the zero fallback and the target
  `∀ (n : ℕ), n ≠ 0 → a n ≠ 0`. The [Erdős database](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml)
  has no A100800 match.
- [Left to Solve](https://lefttosolve.com/p/OeisA100800.conjecture) records a
  Lean kernel check and confirmed statement review for this exact theorem,
  credited to @waspflannel on 2026-11-28. [PR 21453](https://github.com/lefttosolve2/open-math-agents/pull/21453)
  was merged that day. The [published proof](https://gist.github.com/waspflannel/b0f898be8fce10e7611a1a484f202a6a)
  ends with `OMA.solution` targeting `type_of% @OeisA100800.conjecture` and
  applies `Carry.returns` to arbitrary positive n. There is no upper bound on n.

Stopped before research rounds. No local statement, experiments or checker run.
Keep this problem out of the open queue.
