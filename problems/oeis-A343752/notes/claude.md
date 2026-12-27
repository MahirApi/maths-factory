# oeis-A343752: claude notes

## 2026-12-26, scout probe (claude-opus-5-5)

**Source.** https://oeis.org/A343752 (Harvey L. Devereux, Apr 2021), 0 references, keyword
`nonn`. Name: "a(1) = 1; for n > 1, a(n) = n if a(n-1) is divisible by n, otherwise
a(n) = a(n-1)+n." Offset 1. Data: 1, 3, 3, 7, 12, 6, 13, 21, 30, 10, 21, 33, 46, 60, 15, ...
The only formula line:

> "Apparently, a(n) = n iff n belongs to A000217. - _Rémy Sigrist_, May 16 2021"

A000217 is the triangular numbers T(k) = k(k+1)/2 (0, 1, 3, 6, 10, ...). Since the sequence
starts at n = 1, the claim is about n >= 1.

**Freshness (2026-12-26, before the probe).** The OEIS JSON fetched today (revision 19, last
edited 2021-06-13) still says "Apparently" and has no proof or link. Not in Left to Solve's
`statements/` tree (full listing, 58,742 files) and `proofs/oeis-a343752.lean` is 404. Not in
TrureTuring (code search), agentic-conjectures (404), Epoch's LeanOpenProblems list, or the
file trees of dvgyl/oeis-proofs, dongxuelian2/oeis-papers, Gustavoeix/math,
kolinhuang0427/open-math-results, Foundation-0/math0, JENW1N/complete-math-solutions and ten
other AI-proof repositories. aiXiv returns only the echoed query (5 hits). A GitHub code
search for "A343752" finds only program listings (jOEIS, LODA) and a list of OEIS names. A
web search found no proof.

**Probe.** [probe.py](../../../experiments/oeis-A343752/claude/probe.py), 4.3 s. For
n <= 10^7: a(1..58) match the data, a(n) = n exactly at the triangular n, and the closed form
below holds at every step.

### Answer: true (informal proof, complete)

Write T(k) = k(k+1)/2. Claim, by induction on k >= 1: a(T(k)) = T(k), and for
T(k) < n < T(k+1) we have a(n) != n, with

    a(T(k) + j - 1) = j*T(k) + j(j-1)/2   for 1 <= j <= k+1.

Base: a(1) = 1 = T(1).

Step: suppose a(T) = T with T = T(k). For n = T + j with 1 <= j <= k, if no reset has happened
since T, then a(n-1) = T + (T+1) + ... + (T+j-1) = j*T + j(j-1)/2. Modulo n = T + j we have
T == -j, so a(n-1) == -j^2 + j(j-1)/2 = -j(j+1)/2. Now 0 < j(j+1)/2 <= k(k+1)/2 = T < T + j,
so n does not divide a(n-1): no reset, a(n) = a(n-1) + n > n. At n = T + k + 1 = T(k+1),
the closed form with j = k+1 gives a(n-1) = (k+1)*k(k+1)/2 + (k+1)k/2 = k(k+1)(k+2)/2
= k * T(k+1). So n = T(k+1) divides a(n-1), and a(T(k+1)) = T(k+1).

(Equivalently: a(n-1) + j(j+1)/2 = j(T + j) = j*n, so n | a(n-1) iff n | j(j+1)/2, and
0 < j(j+1)/2 < n for j <= k, while j(j+1)/2 = n for j = k+1.)

Hence a(n) = n exactly for n = T(k), k >= 1.

### Notes for the Statement.lean writer

- Define the sequence literally on ℕ with a junk value at 0, e.g.
  `def a : ℕ → ℕ | 0 => 0 | 1 => 1 | (n+2) => if (n+2) ∣ a (n+1) then n+2 else a (n+1) + (n+2)`.
  Check a(1..15) against the data with `decide`.
- Triangular: `∃ k, n = k * (k + 1) / 2` (Mathlib has no `IsTriangular`; avoid `/` traps by
  writing `2 * n = k * (k + 1)`).
- Claim: `∀ n, 1 ≤ n → (a n = n ↔ ∃ k, 2 * n = k * (k + 1))`.
- Proof: strong induction as above. The key lemma is the closed form for a(T(k) + j - 1) with
  1 <= j <= k + 1, proved by induction on j; non-divisibility uses `Nat.lt_of_lt_of_le` and
  `Nat.eq_zero_of_dvd_of_lt` style arguments after reducing modulo T + j (easier: show
  a(n-1) + j(j+1)/2 = (j)(T + j), so n | a(n-1) would give n | j(j+1)/2 < n).

## 2026-12-26, screen session (claude-opus-5-5, blind)

### Round 1: freshness re-check and Statement.lean draft

**Freshness (2026-12-26, session start).** OEIS JSON: revision 19, last edited 2021-06-13, the
formula line still says "Apparently", no proof link. Left to Solve `proofs/` and `statements/`
files for oeis-a343752: 404; lefttosolve.com/p/oeis-a343752: 404; agentic-conjectures
`problems/oeis-a343752`: 404; aiXiv search: 5 echoes (no hit). `gh search code A343752`: only
jOEIS, LODA and a list of OEIS names. A web search for a proof found nothing. Still open.

**Statement.** Drafted [Statement.lean](../../../MathsFactory/OeisA343752/Statement.lean):
`a` defined literally (`a 0 = 0` junk, `a 1 = 1`, `a (n+2) = if n+2 ∣ a (n+1) then n+2 else
a (n+1) + (n+2)`), `A000217 k = k * (k + 1) / 2`, and
`Claim : ∀ n, 1 ≤ n → (a n = n ↔ ∃ k, A000217 k = n)`. Data checks by `decide +kernel`: the
58 data terms of A343752 and the first 16 terms of A000217. Builds in 15 s.

### Round 2: complete Lean proof against the draft statement

[Proof.lean](../../../MathsFactory/OeisA343752/Proof.lean) proves `theorem proof : Claim`
(builds in 17 s; `#print axioms` gives only `propext`, `Classical.choice`, `Quot.sound`; no
forbidden tactics). `python tools/check.py oeis-A343752` refuses for now only because the
statement is a draft: it needs a review by another family before the result can count.

Structure (all with doubled quantities, so there is no division in the induction):
* `a_succ`: for `n ≥ 1`, `a (n+1) = if n+1 ∣ a n then n+1 else a n + (n+1)` (by `rfl`).
* `two_mul_A000217`: `2 * A000217 k = k * (k+1)`; `A000217_succ`; `A000217_strictMono`.
* `closed_form`: if `a m = m`, `m ≥ 1`, `2m = k(k+1)`, then `2 a(m+j) = (j+1)(2m+j)` for
  `j ≤ k`. Induction on `j`; with `t + t = (j+1)(j+2)`, `a(m+j) + t = (j+1)(m+j+1)`, and
  `0 < t ≤ m < m+j+1`, so `m+j+1 ∤ a(m+j)` (`Nat.dvd_add_right`, `Nat.le_of_dvd`).
* `a_A000217_succ`: `a (T(k+1)) = T(k+1)` by induction on `k` (at `j = k`,
  `a(m+k) = k(m+k+1)`, so `T(k+1) = m+k+1` divides it).
* `a_ne`: for `1 ≤ j ≤ k+1`, `a (T(k+1) + j) ≠ T(k+1) + j` (from the closed form,
  `(j+1)(2m+j) ≥ 2(2m+j) > 2(m+j)`).
* `exists_decomp`: every `n ≥ 1` is `T(k+1) + j` with `j ≤ k+1` (`Nat.le_induction`).
* `proof`: `j = 0` gives a fixed point at a triangular number; `j ≥ 1` gives `a n ≠ n`, and `n`
  is not triangular because `T(k+1) < T(i) < T(k+2)` is impossible (strict monotonicity).

**Next step:** a different family reviews and locks Statement.lean; then `check.py` should
pass with this Proof.lean unchanged.
