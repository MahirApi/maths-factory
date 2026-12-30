# oeis-A373016: claude notes

## 2026-12-30 scout round 1 (claude-opus-5-5)

**Candidate added:** A373016, a(n) = least k >= 1 with 3n^2+2n+k a square. The comment says
the fixed points 3, 48, 675, 9408, ... "appear to be the positive terms of A007654" (k such
that the sample standard deviation of 1..k is an integer, i.e. k(k+1)/12 is a square).

**Freshness (phrasings searched):**
- WebSearch `"A373016" OEIS fixed points A007654 proof`: no hit about either sequence.
- WebSearch `smallest square greater than 3n^2+2n equals n iff 3n(n+1) square "standard deviation" integer Pell`: only general Pell material.
- OpenAlex `least square greater than 3n^2+2n fixed points standard deviation integer` and
  `integer standard deviation consecutive integers Pell equation`: nothing relevant.
- OEIS history of A373016: the last edits (Dec 12-13 2026, Robert Israel, Hugo Pfoertner) add a
  b-file and the a(n) = 1 iff n in A122770 formula; the "appear" comment is untouched.
- A007654 page: no mention of A373016 or 3n(n+1).
- Left to Solve: lefttosolve.com/p/oeis-a373016 and statements/oeis-a373016.lean both 404.
- tools/new_problem.py's GitHub search listed no hits.

**Probe:** `python experiments/oeis-A373016/claude/probe.py 1000000` (17.8 s). a(n) matches
the OEIS data for n = 1..72 and brute force for n <= 3000. Fixed points for n <= 10^6:
3, 48, 675, 9408, 131043, exactly the k <= 10^6 with k(k+1)/12 a square (the sample variance
was computed literally with fractions for k <= 2000).

**Informal proof:** let b = 3n^2+2n. a(n) = n iff b + n = 3n(n+1) = m^2 is a square and no square
lies strictly in (b, m^2). The second is automatic: (m-1)^2 = m^2 - 2m + 1 <= b iff n + 1 <= 2m,
and m >= n + 1 (since 3n^2+3n >= (n+1)^2 for n >= 1). For the first: 3n(n+1) = m^2 forces 3 | m,
so n(n+1) = 3t^2, and t is even because n(n+1) is even, so n(n+1)/12 = (t/2)^2. The converse is
the same computation backwards.

**Statement notes for the first screen:** define a(n) by `Nat.find` over k >= 1. Define A007654
literally: for k >= 2, the sample variance (1/(k-1)) * sum_{i=1}^k (i - (k+1)/2)^2 in Q equals
s^2 for some natural s. Add `example`s for a(1) = 4, a(2) = 9, a(3) = 3.

**Also dropped this round:** A363228 (Mathar's conjecture a(n) = v_4(F(6n)), and the other
6-sections of v_4(F(m)) are 0). It follows in one line from Lengyel's published formula for the
2-adic valuation of Fibonacci numbers (v_2(F_m) = 0, 1, v_2(m)+2 when m is not divisible by 3,
when m = 3 mod 6, and when 6 | m). So a paper already gives it.

**Next:** screen oeis-A373016. Write Statement.lean, then the Lean proof (Nat.find_eq_iff, nlinarith).

## 2026-12-30 screen round 1 (claude-opus-5-5, blind): ALREADY SOLVED

**Freshness check result: the claim already has a proof, written out and in Lean, from before
this problem was added.** The scout's freshness search (above) missed it.

- Source: Ivan Grigin, repository `IvanGrigin/oeis-lean-proofs`, folder `oeis-b10`.
  - Lean file: https://raw.githubusercontent.com/IvanGrigin/oeis-lean-proofs/main/oeis-b10/lean/A373016.lean
  - README with a written proof: https://raw.githubusercontent.com/IvanGrigin/oeis-lean-proofs/main/oeis-b10/README.md
  - Commit: https://github.com/IvanGrigin/oeis-lean-proofs/commit/2fae30056612efe988f96ccc120c0bdf10c0b22f ,
    author and committer date **2026-11-29T04:16:17Z** (GitHub API). That is a month before this
    problem was added (2026-12-30).
- What I checked myself (WebFetch, which gives summaries rather than raw text):
  - `noncomputable def a (n : ℕ) : ℕ := Nat.find (exists_sq n)`, with
    `exists_sq n : ∃ k, 0 < k ∧ IsSquare (3 * n ^ 2 + 2 * n + k)`. This is A373016 exactly.
  - `var k := (∑ i ∈ Icc 1 k, ((i:ℚ) - ((k:ℚ)+1)/2)^2) / ((k:ℚ) - 1)` (sample variance), and
    `isA007654 k := k ≠ 1 ∧ ∃ m : ℕ, var k = (m:ℚ)^2`.
  - `theorem oeis_A373016_fixed (k : ℕ) (hk : 1 ≤ k) : a k = k ↔ isA007654 k`. This is the whole
    claim (for every n ≥ 1, a(n) = n iff n is a positive term of A007654), with the definitions
    this problem file proposed.
  - The fetch reports no `sorry`, `admit`, `axiom` or `native_decide` in the file. I did not
    compile it. The repo itself says it was checked on Lean 4.36.0 but not with a from-scratch build.
- The Lean file's lemmas (`fixed_iff`, `sq_iff`, `var_eq`, as I saw them) follow the same steps
  as the scout's informal proof above: a(k) = k iff 3k^2+3k is a square; that holds iff k(k+1)/12
  is a square; the sample variance is k(k+1)/12 for k ≥ 2; and k = 1 is handled separately. The
  README's written proof has the same steps, according to the separate paper search; I did not
  open the README myself this round. I re-checked the argument by hand and it is correct.
- Other sources the separate paper search gave: sarveshkapre/discoveries PR #210 (a different
  question, about equality in the bounds; it links the Grigin proof), and the OEIS entries
  A373016, A007654 and A011944 (the arithmetic fact m^2 = k(k+1)/3 for k in A007654 is stated
  there without proof). The joeis hit (archmageirvine/joeis A373016.java) only computes the
  sequence and has no proof.

**Range checked by computer:** none new this round (the scout's probe covered n ≤ 10^6).

**Outcome:** `already-solved`. No Statement.lean or Proof.lean was written. Nothing more to do
here as an open problem.
