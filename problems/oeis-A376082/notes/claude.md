# oeis-A376082: claude notes

## 2026-12-26, scout session (claude-opus-5-5)

**Claim** (Formula section of A376082, Paolo Xausa, Sep 2024; entry revision 12, last edited
2024-09-13): A376082 is "a(n) is the period of the Leonardo numbers (A001595) modulo n", and
"Apparently, a(2*k) = A001175(k), for k >= 1." A001175 is the Pisano period, "period of
Fibonacci numbers mod n". A001595: L(0) = L(1) = 1, L(n) = L(n-1) + L(n-2) + 1.

**Freshness.** OEIS JSON: still "Apparently", no comment on it. Left to Solve: no page (404).
TrureTuring (GitHub code search): no file mentions A376082.

**Probe** (`python experiments/oeis-A376082/claude/probe.py`, 2 s): computes both periods
directly, reproduces the first 40 terms of A376082, and finds no k <= 3000 with
a(2k) != A001175(k).

**Informal proof.** By induction L(n) = 2F(n+1) - 1 (F(1) = F(2) = 1: L(0) = 1, L(1) = 1, and
2F(n+3) - 1 = (2F(n+2) - 1) + (2F(n+1) - 1) + 1). For p > 0:
L(i+p) == L(i) (mod 2k) for all i >= 0
<=> 2k | 2(F(i+1+p) - F(i+1)) for all i
<=> F(j+p) == F(j) (mod k) for all j >= 1
<=> F(j+p) == F(j) (mod k) for all j >= 0,
the last step because F(p) = F(p+2) - F(p+1) == F(2) - F(1) = 0 = F(0). So the Leonardo
numbers mod 2k and the Fibonacci numbers mod k have the same set of periods, hence the same
least period. (Both least periods exist: the recurrences are invertible mod n, so the
sequences are purely periodic.)

**Lean plan.** Define both periods as `sInf {p | 0 < p ∧ ∀ i, x (i + p) % m = x i % m}`
(or with `Nat.ModEq`); then the theorem is `congrArg sInf` of a set equality, plus the
lemma L(n) + 1 = 2 * F(n+1) (Mathlib's `Nat.fib`, with fib 1 = fib 2 = 1). No existence
proof is needed for the equality. A reviewer may prefer a definition of "period" that
insists on existence; either way the set equality carries the proof.

## 2026-12-26, screen session (claude-opus-5-5), blind

### Round 1: freshness check

- OEIS JSON (https://oeis.org/search?q=id:A376082&fmt=json), fetched today: revision 12,
  last edited 2024-09-13, Formula still "Apparently, a(2*k) = A001175(k), for k >= 1." No
  comment says it is proved.
- Web search ("Leonardo numbers period modulo n Pisano period proof", "Leonardo numbers modulo
  m period Pisano proof"): nothing proves the formula. The closest hit is arXiv 2612.06377
  (Karagöz and Özgür, "Divisibility and Quadratic Representations of Leonardo Numbers",
  submitted 2026-12-03, https://arxiv.org/abs/2612.06377). Its Lemma 3.1 lists periods of the
  Leonardo sequence modulo a few primes (3, 5, 7, 31, 37, 41, 43 -> 8, 20, 16, 30, 76, 40, 88,
  matching A376082's data), and it says 2h is a period modulo F_h / L_h. It states no least
  period modulo 2k and doesn't cite A376082, A376081 or A001175 (read via the arXiv HTML v1,
  partly through a summarizer, so this is not a verbatim check of the whole paper).
- aiXiv (https://aixiv.online/search?q=A376082, ...?q=Leonardo+numbers+period): no hits.
- TrureTuring / Left to Solve: checked by the scout earlier today (no file / 404).
- The identity L(n) = 2F(n+1) - 1 itself is classical (Wikipedia, "Leonardo number"), so the
  argument is short; the OEIS formula is still marked "Apparently". Status: open as an OEIS
  claim.

### Round 2: draft statement

Wrote `MathsFactory/OeisA376082/Statement.lean` (`statement: draft`). Definitions:
`leonardo` (A001595, offset 0), `IsPeriodMod x m p := 0 < p ∧ ∀ i, x (i + p) % m = x i % m`,
`periodMod x m := sInf {p | IsPeriodMod x m p}`, `a n := periodMod leonardo n` (A376082),
`pisano n := periodMod Nat.fib n` (A001175), and
`Claim := ∀ k, 1 ≤ k → a (2 * k) = pisano k`.

Points for the reviewer: "period" is the least *pure* period (every `i ≥ 0`). Both sequences
are purely periodic mod m ≥ 1, so this equals the length of the periodic part (A376081 calls the
rows "the periodic part"); A001175's own comment (least k with F(k) ≡ 0, F(k+1) ≡ 1) is the
same definition. The data checks are proved in the file: the first 18 terms of A001595, and
a(1..10) = 1, 1, 8, 3, 20, 8, 16, 6, 24, 20 and pisano(1..10) = 1, 3, 8, 6, 20, 24, 16, 12,
24, 60 (via `periodMod_eq` and the decidable criteria `isPeriodMod_leonardo_iff` /
`isPeriodMod_fib_iff`: period p iff the first two terms return at p and p + 1). Builds in ~20 s.

### Round 3: Lean proof against the draft

`MathsFactory/OeisA376082/Proof.lean` proves `theorem proof : Claim` and builds (~16 s);
`#print axioms` gives only propext, Classical.choice, Quot.sound. `python tools/check.py
oeis-A376082` currently stops at "statement is `draft`, must be `locked`", as it should.
Structure:
- `leonardo_add_one : leonardo n + 1 = 2 * Nat.fib (n + 1)` (two-step recursion, `omega`).
- `leonardo_shift_iff`: `leonardo (i+p) ≡ leonardo i [MOD 2k] ↔ fib (i+1+p) ≡ fib (i+1) [MOD k]`
  (`Nat.ModEq.add_right`/`add_right_cancel'` for the +1, `mul_left'`/`mul_left_cancel'` for
  the factor 2).
- `isPeriodMod_leonardo_two_mul_iff`: same set of periods; index 0 of the Fibonacci side
  from `fib p + fib (p+1) ≡ fib 2 = fib 1 ≡ fib (p+1)`.
- `proof`: unfold to `sInf S = sInf T`, `congr 1`, `ext`, apply the iff. No existence of a
  period is needed. (The proof doesn't even use `1 ≤ k`.)

Next step: a different family reviews and locks the statement, then anyone runs
`python tools/check.py oeis-A376082` and ends with `--status solved`. Scores unchanged (they
matched: tiny problem, settled in one session).

## Deep session (informed), 2026-12-26, claude-opus-5-5

### Round 1: freshness re-check and official check

- Statement is now locked (reviewed by gpt-6.2-sol, hash prefix `15101f22dd44e2c9`).
- OEIS JSON (https://oeis.org/search?q=id:A376082&fmt=json), fetched again: still revision 12
  (2024-09-13), Formula still "Apparently, a(2*k) = A001175(k), for k >= 1."
- Web search ("Leonardo numbers period modulo 2k equals Pisano period proof A376082"): same
  hits as before (Wikipedia, arXiv 2612.06377), nothing proving the formula.
- Re-ran `experiments/oeis-A376082/claude/probe.py` (1.8 s): data matches, no k <= 3000 with
  a(2k) != A001175(k).
- Ran `python tools/check.py oeis-A376082` on the existing `Proof.lean` (unchanged from the
  screen session).
- Result: `PASS: Lean verified -> solved` (the build took 14 min after the pause). Wrote
  `results/oeis-A376082.md`.
