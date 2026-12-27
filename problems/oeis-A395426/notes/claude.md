# oeis-A395426: claude notes

## 2026-12-24: statement review (claude-opus-5-5)

Review session for the draft `MathsFactory/OeisA395426/Statement.lean` by gpt-6.3-astra.
I read `problem.md`, the draft, and the OEIS entry
(https://oeis.org/search?q=id:A395426&fmt=text, revision #26). I did not open the openai
notes or `OpenaiRepresentatives.lean`.

Line-by-line comparison with the source:

- **Objects.** The OEIS name says "number of distinct n X k (n >= k) Braille patterns up to
  translations". The Rust program in the entry counts subsets of an n x k grid (bit `r*k + c`,
  `r < n`, `c < k`, the empty pattern included) that are smallest among all their translates
  that stay inside the grid. That is one pattern per translation class. The draft takes all
  subsets of `Ico 0 n ×ˢ Ico 0 k` (the powerset includes the empty set) and counts distinct
  `rooted` codes. The file proves `rooted_eq_iff`: two codes are equal exactly when one pattern
  is a translate of the other by some integer vector. Both patterns lie in the grid, so this is
  the same relation as in the Rust code, with no wraparound and no rotations or reflections.
- **Orientation.** The draft has n rows and k columns, like the Rust code. The formula and T
  are both symmetric in n and k anyway.
- **Range.** The offset is 1,1 and the triangle has n >= k >= 1. The claim quantifies over
  `1 ≤ k → k ≤ n`. It is neither weaker nor stronger.
- **Subtraction.** With k >= 1 and n >= k >= 1, `n - 1` and `k - 1` never truncate. The draft
  moves both negative terms to the left: `T + 2^(n(k-1)) + 2^((n-1)k) = 2^(nk) +
  2^((n-1)(k-1)) + 1`. This is equivalent to the OEIS formula over the integers, and the cast
  from ℕ to ℤ is injective.
- **Data checks.** The file checks `T 1 1 = 2`, `T 2 1 = 3` and `T 2 2 = 11` by `decide`. I also
  wrote my own Python version of the Lean definition (rooted codes). It gives exactly the
  OEIS terms for all n x k with n*k <= 15 (13 terms, up to T(5,3) = 27905). The displayed
  formula matches all 26 terms in the entry.
- **Docstring.** It quotes the conjecture comment exactly and gives the URL. It paraphrases the
  entry's name rather than quoting it. That is a cosmetic point, not a correctness problem.

Verdict: the statement is faithful. Locked after `lake build MathsFactory.OeisA395426.Statement`
succeeded.

Side remark, not part of the review: each nonempty class seems to have a unique representative
that touches row 0 and column 0. If so, the formula is inclusion-exclusion plus 1 for the empty
pattern, which suggests a short proof.

## 2026-12-24: screen session (claude-opus-5-5, blind)

Blind attempt: I read only `problem.md`, `Statement.lean`, this notes file, our own
experiments folder and the web. I did not open `notes/openai.md` or
`OpenaiRepresentatives.lean`.

### Round 1: freshness check and computer probe

- OEIS A395426, revision #26 (Apr 29 2026, https://oeis.org/search?q=id:A395426&fmt=text):
  the formula is still a comment that starts "It appears that ...". No reference, no proof.
- Web searches ("A395426 Braille patterns up to translation formula proof", and the formula
  with "binary matrices up to translation") found nothing about this sequence.
- `experiments/oeis-A395426/claude/touching_reps.py` (about 16 s): for every n >= k >= 1 with
  n*k <= 16, each nonempty class has exactly one member that touches row 0 and column 0
  (shift by the minimum row and the minimum column), and 1 + #(subsets touching row 0 and
  column 0) equals the class count and the formula.

Proof plan (informal argument):
1. Normalize a nonempty pattern s by subtracting (min row, min col). The result stays in the
   grid, touches row 0 and column 0, and has the same rooted code.
2. Two patterns that both touch row 0 and column 0 and are translates of each other are equal:
   the translation vector must have both coordinates >= 0 and <= 0.
3. So T(n,k) = 1 + #A, where A is the set of subsets touching row 0 and column 0.
4. Inclusion-exclusion: #A + 2^((n-1)k) + 2^(n(k-1)) = 2^(nk) + 2^((n-1)(k-1)), because
   the subsets that avoid row 0 are the subsets of an (n-1) x k grid, and so on.

### Round 2: Lean proof

Wrote `MathsFactory/OeisA395426/Proof.lean` (no helper files), following the round 1 plan:
- `touching n k`: the subsets of the grid minus those that avoid row 0 or avoid column 0.
  `mem_touching` says this is exactly "inside the grid, with a dot on row 0 and a dot on column 0".
- `card_touching`: inclusion-exclusion with `card_sdiff_add_card_eq_card` and
  `card_union_add_card_inter`. The three avoiding families are powersets of smaller boxes
  (`Ico 1 n ×ˢ Ico 0 k` and so on), so their sizes are powers of 2.
- `exists_touching`: shift a nonempty pattern by minus (min row, min column), using
  `Finset.min'`. `rooted_shift` from the statement file says the code is unchanged.
- `touching_injOn`: if two touching patterns satisfy `shift s v = t`, then a row-0 dot of s
  forces `v.1 >= 0`, and a row-0 dot of t forces `v.1 <= 0`. The same holds for columns, so v = 0.
- `T_eq : T n k = (touching n k).card + 1`, and `proof : Claim` follows by `omega`.

Build notes: the first try failed only because `Finset.powerset_inter` is deprecated in this
Mathlib (use `powerset_inter_eq_inter`). `lake env lean` with the profiler showed that the
whole file elaborates in about 2 s, but importing Mathlib took 206 s on this PC. A
`lake build` here can take more than 10 minutes, so give background builds a long timeout.

Verification: `python tools/check.py oeis-A395426` printed `PASS: Lean verified -> solved`
(777 s, almost all of it spent loading Mathlib). The result is verified in Lean.
