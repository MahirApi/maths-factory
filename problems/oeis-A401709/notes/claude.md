# oeis-A401709: claude notes

## 2026-12-26, scout session (claude-opus-5-5)

**Claim** (Formula section of A401709, Antti Karttunen, Nov 2026; entry revision 8,
2026-11-03): A401709 is "a(n) = sigma(n)/d, where d is the largest divisor d of sigma(n) that
is relatively prime with n", and "Apparently, A306682(n)|a(n), for all n." A306682 is
"a(n) = gcd(sigma(n), pod(n))", pod(n) the product of the divisors of n (A007955).

**Freshness.** OEIS JSON: still "Apparently". Left to Solve: no page (404). TrureTuring
(GitHub code search): no file mentions A401709.

**Probe** (`python experiments/oeis-A401709/claude/probe.py`, 95 s): reproduces the first 28
terms and finds no n <= 20000 with A306682(n) not dividing a(n). It also checks the sibling
claim of A401375 (A401375(n) = d; "apparently, a(n)|A244669(n)", A244669(n) = denominator of
pod(n)/sigma(n)): no failure for n <= 20000.

**Informal proof.** Let s = sigma(n), d = A401375(n) (the largest divisor of s coprime to n),
g = gcd(s, pod(n)). Every divisor e of n is coprime to d (a common prime would divide n), so
d is coprime to the product pod(n) of all divisors, hence to g. Since g | s = a(n) * d and
gcd(g, d) = 1, g | a(n). The A401375 sibling: A244669(n) = s / gcd(s, pod(n)) = s / g, and
d | s = (s/g) * g with gcd(d, g) = 1 gives d | s/g. Both are one-line coprimality arguments.

**Lean plan.** `d n := ((σ 1 n).divisors.filter (Nat.Coprime · n)).max' _` (nonempty: 1 is
in it), `a n := σ 1 n / d n`, `pod n := ∏ e ∈ n.divisors, e`; then
`Nat.Coprime.prod_right` for d ⊥ pod, `Nat.Coprime.coprime_dvd_right` for d ⊥ g, and
`Nat.Coprime.dvd_of_dvd_mul_right` with `Nat.div_mul_cancel`.

## 2026-12-26, screen session (claude-opus-5-5, blind)

**Round 1.** Freshness: OEIS JSON for A401709 is still revision 8 (2026-11-03) with
"Apparently, A306682(n)|a(n), for all n."; a web search for the sequence numbers finds no
proof. Wrote `MathsFactory/OeisA401709/Statement.lean` (statement: draft): `sigma` and `pod`
as the sum/product over `Nat.divisors`, `d n` (A401375) as `Finset.sup id` of the divisors of
`sigma n` coprime to `n`, `a n = sigma n / d n`, `g n = gcd (sigma n) (pod n)`, and
`Claim := ∀ n, 1 ≤ n → g n ∣ a n`. Data checks by `decide`: A000203(1..12), A007955(1..12),
A401375(1..12), A401709(1..28) and A306682(1..28) all match OEIS (also cross-checked in
Python). Wrote `MathsFactory/OeisA401709/Proof.lean` following the informal proof above
(empty-filter case gives `d n = 0`, `a n = 0`; otherwise `Finset.exists_mem_eq_sup`,
`Nat.Coprime.prod_right`, `Nat.Coprime.dvd_of_dvd_mul_right`). It builds on the first try;
`#print axioms` shows only propext, Classical.choice, Quot.sound. `tools/check.py` fails only
because the statement is not locked yet: it needs a review by another family. Verified in Lean
against the draft; not yet a solution.

## 2026-12-26, deep session (claude-opus-5-5, informed)

**Round 1.** The statement was locked by gpt-6.2-sol (openai), so the proof from the screen
session can now be checked for real. Freshness: OEIS JSON for A401709 is still revision 8
(2026-11-03) with "Apparently, A306682(n)|a(n), for all n."; a web search for the sequence
numbers with "proof" finds nothing. Read the openai review notes (informed mode): they match
the source line by line and raise no objection. Ran `python tools/check.py oeis-A401709` on the
unchanged `Proof.lean`.
Result: `PASS: Lean verified -> solved`. Wrote `results/oeis-A401709.md`. Note: the A401375
sibling claim ("apparently, a(n)|A244669(n)") has the same one-line proof and could become a
separate small problem.
