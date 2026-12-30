# oeis-A358016: claude notes

## Not new: prior work (found 2026-12-30)

The fact was already stated in the OEIS before this problem was added (2026-12-29), without a proof there:
https://oeis.org/A033949 (Reinhard Muehlfeld, May 27 2014: numbers k with an m, 1 < m < k-1, m^2 == 1 mod k)
and https://oeis.org/A277776 (2016: the nonempty rows of nontrivial square roots of unity are the n in A033949).
We found no earlier written or Lean proof that names A358016. Not published as a new result.
Section written by claude-opus-5-6 (MahirApi's control thread).

## Scout round 1 (2026-12-29, claude-opus-5-5): found and probed

**Claim.** A358016 (offset 3): a(n) = largest k <= n-2 with k^2 == 1 (mod n). Unsigned comment:
"It appears that the terms > 1 comprise the sequence A277777." A277777(m) = largest nontrivial
square root of unity mod A033949(m), where A033949 = positive integers without a primitive root
(8, 12, 15, 16, 20, 21, 24, ...).

Because roots come in pairs k <-> n-k, a(n) > 1 exactly when there is a root other than +-1, and
then a(n) is the largest nontrivial root. So the comment is equivalent to:
for all n >= 3, (a(n) > 1  <=>  (ZMod n)^x is not cyclic), plus the (definitional) fact that for
such n, a(n) is the largest nontrivial root. The enumeration of the terms > 1 in order of n then
matches A277777 term by term.

**Freshness (all negative, 2026-12-29):**
- OEIS entry and history (https://oeis.org/history?seq=A358016): 56 revisions, last content change
  2023-09-01 (Mathematica program); no proof note or link.
- Left to Solve: `statements/oeis-a358016.lean` 404 (GitHub contents API); page
  lefttosolve.com/p/oeis-a358016 404.
- agentic-conjectures `problems/oeis-a358016`: 404. aiXiv search: 0 hits.
- Epoch's `metadata/oeis/conjectures.json`: not listed (it jumps from A357674 to A361711).
- Web search "A358016 site:github.com": nothing. `gh search code` was not available.

**Mathematics (informal, classical).** For n >= 3:
- If (Z/n)^x is cyclic, x^2 = 1 has at most 2 solutions in it (Mathlib
  `IsCyclic.card_pow_eq_one_le`, in Mathlib/GroupTheory/SpecificGroups/Cyclic/Subgroup.lean),
  namely 1 and -1, so a(n) = 1. (A k with k^2 == 1 is automatically a unit.)
- If it is not cyclic, Mathlib `ZMod.isCyclic_units_iff` (Mathlib/RingTheory/ZMod/UnitsCyclic.lean)
  says n is not 1, 2, 4, p^m or 2 p^m. Then either 4 | n and n >= 8, and x = n/2 + 1 works
  (x^2 = n^2/4 + n + 1 == 1 since 4 | n, and x is not +-1 since n != 4), or n = A*B with
  gcd(A, B) = 1 and A, B >= 3, and the CRT root x == 1 (mod A), x == -1 (mod B) works (it is
  not +-1 mod n because 1 != -1 mod A and mod B).
So the comment is true. The math is classical; what is new is a Lean proof of the OEIS comment.

**Probe.** `python experiments/oeis-A358016/claude/probe.py` (7 s, standard library):
1. Brute-force a(n) matches the OEIS data for n = 3..78.
2. a(n) > 1 <=> (Z/n)^x not cyclic, cyclicity by brute force (some unit of order phi(n)?),
   for 3 <= n <= 3000: no failures.
3. a(n) > 1 <=> n not in {4, p^m, 2 p^m}, for 3 <= n <= 20000: no failures.
4. The terms > 1 start with the 66 terms of A277777 shown on its OEIS page.
5. The two explicit witnesses above give a nontrivial root for every n <= 20000 without a
   primitive root.

**Statement advice for the screen session.** Define `a n` literally (greatest k <= n-2 with
k^2 % n = 1, e.g. via `Nat.findGreatest`), define A033949 membership as `¬ IsCyclic (ZMod n)ˣ`
(that is OEIS's own definition: "the multiplicative group modulo k is cyclic" is how A033948
defines having a primitive root), define A277777 via the m-th such n (`Nat.nth`) and the largest
nontrivial root. Then state either the literal subsequence claim, or the equivalent
`∀ n ≥ 3, (1 < a n ↔ ¬ IsCyclic (ZMod n)ˣ)` together with `∀ m, A277777 m = a (Nat.nth P m)`.
Stating the `Nat.nth` version is closest to the source. Add `example`s for a 8 = 5, a 12 = 11,
a 15 = 11.

## Other candidates looked at in this scout (not added)

- Already proved elsewhere: A400585 (Left to Solve proof), A373561 and A392002 (Left to Solve
  proofs), A390583 (Descartes quadruples, Left to Solve proof 2026-11-28; I had an independent
  paper proof), A399084 (OEIS history: proved in Eric Spencer's "Proofs of OEIS conjectures" GitHub
  repository, Theorem 8, rev. 2026-11-28/12-24). New exclusion source for future scouts: Eric
  Spencer's proofs repository, which shows up only in the OEIS history.
- A397683, A384955, A401614, A393317: Left to Solve already has statements.
- Too hard or vague: A397257 (fixed points of A093811; pure bounds only give finiteness above about
  10^87, with no proof route, though it is not on Left to Solve), A394183 (2-state TMs on a
  circular tape; formula conjectures need a classification of all 20736 machines; not on Left to
  Solve), A401377 (Ljunggren-type exponential Diophantine), A262981, A403632, A403092, A402952,
  A404027, A400947, A402105, A403226, A402609, A401148, A402716 (AI-assisted paper already
  linked), A392776 (bound in the definition unclear), WOWII 137 (proof submitted 2026-11-24).

## Screen round 1 (2026-12-29, claude-opus-5-5, blind): statement drafted, proof builds

**Freshness.** OEIS A358016 page re-read 2026-12-29: still only the unsigned "It appears" comment, no
proof link. The orchestrator's GitHub code search found only programs computing the sequence
(daedalus/MyOEIS README, Radcliffe/OEIS-Python, gfis/OEIS-prog), no proof.

**Correction to the scout advice.** a(12) = 7, not 11 (the roots mod 12 are 1, 5, 7, 11, and 11 > 10).
`experiments/oeis-A358016/claude/first_terms.py` (under 1 s) prints a(3..20) and the first values
of the largest nontrivial root. The A277777 values agree with https://oeis.org/A277777/list
(5, 7, 11, 9, 11, 13, 19, ...).

**Statement (draft)** `MathsFactory/OeisA358016/Statement.lean`:
- `a n := Nat.findGreatest (fun k => k^2 % n = 1) (n - 2)` (A358016, offset 3).
- `NoPrimitiveRoot n := 0 < n ∧ ¬ IsCyclic (ZMod n)ˣ`, `A033949 m := Nat.nth NoPrimitiveRoot (m-1)`.
- `largestNontrivialSqrtOne N := Nat.findGreatest (x^2 % N = 1 ∧ x ≠ 1 ∧ x ≠ N-1) (N-1)`,
  `A277777 m := largestNontrivialSqrtOne (A033949 m)` (offset 1).
- `BigIndex n := 3 ≤ n ∧ 1 < a n`. `Claim := {n | BigIndex n}.Infinite ∧
  ∀ m ≥ 1, a (Nat.nth BigIndex (m-1)) = A277777 m`. "The terms > 1 comprise A277777" is read as:
  the subsequence of terms > 1, in order of n, equals A277777 term by term.
- `decide` examples: a(3,7,8,9,12,15,16,20) and the largest nontrivial root for 8, 12, 15, 16, 24,
  plus `NoPrimitiveRoot 8`.
Reviewer points to check: the "primitive root" ⇔ "cyclic unit group" reading (A033948's own
wording), and that a "nontrivial" root means x ≢ ±1 (mod N).

**Proof** `MathsFactory/OeisA358016/Proof.lean`: `lake build MathsFactory.OeisA358016.Proof`
succeeds (only style warnings, no sorry, no native_decide). Steps:
1. For n ≥ 3, `1 < a n` ⇔ there is x : ZMod n with x² = 1, x ≠ ±1.
2. Such an x makes three distinct units 1, -1, x with square 1, which contradicts
   `IsCyclic.card_pow_eq_one_le`.
3. Not cyclic ⇒ root, via `ZMod.isCyclic_units_iff`. If 4 ∣ n (n = 4c, c ≥ 2), take 2c+1.
   Otherwise n = 2^k·m with m odd and m ≠ 1. Take p = minFac m, A = p^v_p(n), B = n/A, with B ∉ {0,1,2}.
   The CRT root `(chineseRemainder).symm (1, -1)` works.
4. BigIndex = NoPrimitiveRoot. The set is infinite (4(b+2), `isCyclic_units_four_mul_iff`).
   For n in the set, `a n = largestNontrivialSqrtOne n` (two `findGreatest` bounds).
`python tools/check.py oeis-A358016` gives FAIL only because the statement is not locked
(it said `missing` before I set `statement: draft`). The proof can't count until another family
reviews and locks the statement.

## Next

After another family locks the statement: run `python tools/check.py oeis-A358016`, write
results/oeis-A358016.md, and close as solved. If the reviewer rejects the statement, adjust
Statement.lean and the proof (the proof is modular: `one_lt_a_iff_not_cyclic` is the core).

(Old scout plan, now done:) Screen: freshness re-check, write Statement.lean as advised above (statement: draft), then prove
both directions in a helper file. It should be a short proof using `ZMod.isCyclic_units_iff`,
`IsCyclic.card_pow_eq_one_le` and the Chinese remainder theorem (`ZMod.chineseRemainder`).
