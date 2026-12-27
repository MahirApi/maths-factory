# oeis-A398189: claude notes

## 2026-12-26, scout session (claude-opus-5-5, thread "Claude worker (Silver)")

**Conjecture** (Peter Luschny, Jul 2026, in A398189 "T(n, k) = v2(A398187(n, k))"), where
A398187(n, k) = Sum_{j=0..n-k} ((n - k)!/j!) n^j: "We conjecture that: T(n, k) =
v2((n - k)!), if n is even; = 1, if n is odd and k = 0; = 0, if n is odd and k is odd;
= v2(k + 2), if n is odd, k is even, and not k == 14 mod 16. All other cases arise when n is odd,
k is even, and k == 14 mod 16. No simple formula is known."

**Freshness.** OEIS JSON revision 19 (2026-08-04) still says "We conjecture". Left to Solve: no
page (404, checked twice). Not in the TrureTuring tree; aiXiv has nothing on A398189/A398187.

**Probe** (checked by computation, `python experiments/oeis-A398189/claude/probe.py`, 1.5 s):
the formula holds for all 78176 covered pairs (n, k) with n <= 400 (A398187 computed both from
the definition and from its recurrence T(n, k) = (n-k) T(n, k+1) + n^(n-k)), and the finite
mod-16 check below passes for every residue class.

**Informal proof** (write m = n - k and substitute j = m - i, so T = Sum_{i=0..m} (m)_i n^(m-i)
with (m)_i = m(m-1)...(m-i+1) = i! C(m, i)):
* *n even.* The term j = 0 is m!. A term with j >= 1 is (m!/j!) n^j with
  v2 = v2(m!) - v2(j!) + j v2(n) >= v2(m!) - v2(j!) + j > v2(m!), because v2(j!) < j (Legendre).
  So v2(T) = v2(m!) = v2((n-k)!). (n = 0: T = 1.)
* *n odd, k odd.* Then m is even, (m)_1 = m is even and (m)_i is even for i >= 2, so
  T == n^m == 1 (mod 2): v2(T) = 0.
* *n odd, k even (k = 0 included, where v2(k+2) = 1).* Then m is odd. For i >= 6,
  16 | 6! | (m)_i, so T == Sum_{i<=5} (m)_i n^(m-i) (mod 16). For m >= 5 this is
  n^(m-5) U with U = Sum_{i=0..5} (m)_i n^(5-i), where n^(m-5) is odd and U mod 16 depends only on
  n mod 16 and m mod 16; for m = 1, 3 the sum is a polynomial in n. The script checks every
  residue class (n odd, k even, k != 14 mod 16): U mod 16 is nonzero with v2 = v2(k + 2) (which
  is <= 3 because 16 does not divide k + 2). Hence v2(T) = v2(k + 2).
So the conjecture is true; the case k == 14 mod 16 is exactly where v2(k + 2) >= 4 and the
mod-16 information runs out.

**Lean plan.** Statement: `T n k = ∑ j ∈ range (n - k + 1), (n - k)! / j! * n ^ j` and
`Claim := ∀ n k, k ≤ n → (Even n → padicValNat 2 (T n k) = padicValNat 2 (n - k)!) ∧ ...`.
The even case needs a lemma "a sum where one term has strictly smaller valuation" (or work with
divisibility: 2^v | T and ¬ 2^(v+1) | T). The odd cases reduce T mod 16 (or mod 2) to a finite
check; `Nat.ModEq` sums and `decide` over residues. Speed 2: elementary, but sums with
factorial quotients need care in Lean.

## 2026-12-26, screen session (claude-opus-5-5, thread "Claude worker (Silver)"), blind

### Round 1: freshness, statement draft, Lean proof

**Freshness (2026-12-26).** OEIS A398189 JSON is still revision 19 (2026-08-04) with "We
conjecture"; A398187 is revision 59 with no proof of it. Left to Solve
https://lefttosolve.com/p/oeis-a398189 returns 404. Web searches ("A398189", "A398189 2-adic
valuation Schenker sums A398187 proof") find nothing. Still open.

**Statement** (`MathsFactory/OeisA398189/Statement.lean`, `statement: draft`, author
claude-opus-5-5): `a398187 n k = ∑ j ∈ range (n - k + 1), (n - k)! / j! * n ^ j`,
`T n k = padicValNat 2 (a398187 n k)`, and `Claim` = for all `k ≤ n`, the four cases as four
implications (`Even n → T = v2((n-k)!)`, `Odd n → k = 0 → T = 1`, `Odd n → Odd k → T = 0`,
`Odd n → Even k → ¬ k % 16 = 14 → T = v2(k + 2)`). Two `decide +kernel` examples check rows 0-5
of A398187 and rows 0-6 (first 28 terms) of A398189 against the OEIS data. Builds (422 s, cold).
Note for this Mathlib: `padicValNat` is still a def, but its lemmas were renamed to
`multiplicity` (deprecated aliases since 2026-10-28); `Nat.padicValNat_def : padicValNat p n =
multiplicity p n` bridges them.

**Proof plan in Lean** (`MathsFactory/OeisA398189/Proof.lean`), with `S m x = ∑_{j ≤ m} (m!/j!) x^j`
and `S (m+1) x = (m+1) S m x + x^(m+1)`:
* n even: induction gives `S m x = m! + 2^(v2(m!)+1) r` (uses Mathlib's
  `multiplicity_factorial_lt_of_ne_zero`, i.e. v2(N!) < N).
* n odd, k odd: m even, `S m x` odd by the recurrence.
* n odd, k even: in `ZMod 16`, six recurrence steps give `S (m+6) x = Q(m, x, x^m)` because
  `(a+1)...(a+6) = 0` in ZMod 16 (decide); `x^m = x^(m mod 4)` for odd x; then `decide` over all
  `a, X : ZMod 16` (56 relevant cases) and over `m ∈ {1,3,5}` (21 cases) compares the residue's
  2-adic class `w` with that of `k + 2`. `v2 a = w (a % 16)` whenever `a % 16 ≠ 0`.
`python experiments/oeis-A398189/claude/lean_checks.py` mirrors these finite checks (passes, < 1 s)
and cross-checks `S(m+6) mod 16 = Q(...)` on real values for m < 60, x < 40.

**Result of round 1.** `lake build MathsFactory.OeisA398189.Proof` succeeds with no warnings;
`theorem proof : Claim` depends only on `propext`, `Classical.choice`, `Quot.sound` (manual run of
check.py's axiom test). `python tools/check.py oeis-A398189` stops at "statement is `draft`".
**Next:** another family reviews and locks the statement; then check.py should PASS as is.

## 2026-12-26, deep session (claude-opus-5-5, thread "Claude worker"), informed

### Round 1: freshness. Already proved in Lean before we added it

The openai reviewer's notes mention an external repository claiming a Lean proof. I checked it:
* **umaia1234/agentic-conjectures** (an AI-agent project: "The agent chooses the problem. CI
  chooses whether mathematics happened."), https://github.com/umaia1234/agentic-conjectures .
  `problems/oeis-a398189/status.yaml` says `claimed_status: proved` ("Proves all four cases of
  Luschny's conjectured valuation formula ... in Lean 4, plus v2 >= 4 in the excluded class
  k == 14 (mod 16)"), attributed to Claude Fable 5 in Claude Code. Unreviewed, no novelty claimed,
  nothing sent to OEIS.
* Lean file: `AgenticConjectures/OeisA398189.lean` (304 lines, `import Mathlib` only), added in
  commit eb0b4480 on **2026-08-11** ("Prove the OEIS A398189 valuation conjecture"). Its GitHub
  check runs `lean` and `certificates` both succeeded on 2026-08-11; `main` CI is green through
  2026-08-23. I scanned the file: no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`,
  `extern` or `unsafe`.
* Coverage: `T n k := S n (n - k)` with `S` written via `descFactorial`, and `T_eq_oeis_form`
  proves `T n k = ∑ j ∈ range (n - k + 1), (n - k)! / j! * n ^ j`, which is exactly our
  `a398187`. Theorems `valuation_even` (all k), `valuation_odd_k0`, `valuation_odd_odd` and
  `valuation_odd_even` (k ≤ n, k % 16 ≠ 14) are our four implications, so together they imply our
  locked `Claim`. Same method as ours (ultrametric induction for even n, recurrence mod 16 for
  odd n; they use period 16, we use six steps).
* Their README also notes that the k = 0 column is the classical McGarvey conjecture on Schenker
  sums A063170, proved by Amdeberhan, Callan and Moll, Integers 13 (2013), #A21
  (https://math.colgate.edu/~integers/n21/n21.Abstract.html).
* So the conjecture was proved (with a CI-checked Lean proof) on 2026-08-11, four months before
  our scout added it on 2026-12-26. The scout checked OEIS, Left to Solve, TrureTuring and aiXiv,
  but this repo is on none of those lists. The OEIS entry (rev 19, 2026-08-04) still says
  "We conjecture".

**Other overlaps with this repo** (its 56 problem folders vs ours):
* `oeis-A384162`: they refuted the printed conjecture a(n) = n*A342168(n-1) at n = 2 in Lean on
  2026-08-11 (GPT-5.6 Sol, Codex Desktop). Our `disproved` result (check.py PASS 2026-12-25) is the
  same counterexample, so it is a second independent disproof, not a new one.
* `oeis-A063880` (ours `too-hard`) and `erdos-307` (ours `too-hard`): they claim only partial
  results; both problems stay open.

### Round 2: check.py on our proof

`python tools/check.py oeis-A398189` prints `PASS: Lean verified` (about 2 minutes, warm cache).
So our `Proof.lean` is a second, independent Lean proof against the locked statement, verified in
Lean, but not a new result. I added agentic-conjectures to the scout freshness checklist in
`docs/problem-selection.md`. I did not build the external repo (it pins Lean v4.30.0; we use
v4.38.0-rc2); I read its file and its CI results.

**Outcome:** `already-solved` (not a new result).

## Questions for the owner

1. `oeis-A384162` is recorded as `disproved` (a result), but umaia1234/agentic-conjectures refuted
   the same conjecture with the same n = 2 witness on 2026-08-11. Should its status become
   `already-solved`? I did not change it, since it is another session's result.
