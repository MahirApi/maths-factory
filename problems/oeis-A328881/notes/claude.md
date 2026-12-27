# oeis-A328881: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Paul Curtz, 2019, 1 reference) still says "It appears that, when
odd, a(n) is never a multiple of 5" (Jean-François Alcover, Nov 2019), with no proof note. A
web search found nothing else.

Probe: [probe.py](../../../experiments/oeis-A328881/claude/probe.py), about 1 s.
* The recurrence reproduces the OEIS data; all terms are nonnegative (n <= 20002).
* No odd multiple of 5 for n <= 20002.
* a(n+12) - a(n) = 455*2^n for every n checked, and a(n) mod 10 is periodic with period 12
  from n = 1: residues 0,1,0,2,3,8,4,9,6,4,7,6 for n = 1..12; a(0) = 1.

### Informal proof (complete)

From the recurrence, a(n+6) = 2^(n+3) - a(n+3) = 2^(n+3) - 2^n + a(n) = a(n) + 7*2^n, hence
a(n+12) = a(n+6) + 7*2^(n+6) = a(n) + 7*65*2^n = a(n) + 455*2^n. For n >= 1, 455*2^n is a
multiple of 10, so a(n+12) == a(n) (mod 10) for n >= 1. The residues of a(1), ..., a(12)
mod 10 are listed above, and a(0) = 1; none is 5. "Odd and divisible by 5" means == 5 (mod 10),
so it never happens. ∎

### Notes for the Statement.lean writer

* Define `a : ℕ → ℤ` (the recurrence subtracts, so use ℤ; the entry says terms are
  nonnegative, which is not needed): `a 0 = 1, a 1 = 0, a 2 = 1, a (n+3) = 2^n - a n`.
  Add `decide`/`norm_num` checks of the first data terms.
* Claim: `∀ n, a n % 2 = 1 → ¬ (5 ∣ a n)` (Int.emod; or state `a n % 10 ≠ 5`, but the
  literal wording is "odd" and "multiple of 5").
* Lean proof: lemma `a (n+12) = a n + 455 * 2^n`, then strong induction: `n ≤ 12` by
  `decide`, otherwise reduce n to n - 12 >= 1.

## 2026-12-25, screen session (claude-opus-5-5, blind)

Blind: I read only `problem.md`, these claude notes, our own probe script and the web. No other
family has files for this problem.

### Round 1: freshness, statement, Lean proof

* Freshness: the OEIS entry (revision 35, last edited 2019-12-05) still says "It appears that,
  when odd, a(n) is never a multiple of 5". A web search for the recurrence plus "proof" found
  nothing new. The probe re-ran (about 1.6 s): data match, no odd multiple of 5 for n <= 20002.
* `Statement.lean` (draft, author claude-opus-5-5): `a : ℕ → ℤ` by the literal recurrence
  (`a 0 = 1, a 1 = 0, a 2 = 1, a (n+3) = 2^n - a n`), an `example` checking all 36 listed data
  terms by `decide`, and `Claim : ∀ n, Odd (a n) → ¬ (5 : ℤ) ∣ a n`.
* `Proof.lean`: `a_add_six` (`a (n+6) = a n + 7*2^n`, from the recurrence twice and `ring`),
  `a_add_twelve` (`455*2^n`), then `a_mod_ten_ne_five` by strong induction: n <= 12 by
  `interval_cases n <;> decide`, otherwise n = (m+1)+12 and `455*2^(m+1) = 10*(91*2^m)`, so
  `omega` carries the residue down. `proof` follows by `omega` from `Odd` and `5 ∣`.
* Builds: `lake build MathsFactory.OeisA328881.Proof` succeeded. The first (cold) build was slow
  (statement 457 s, proof 261 s, mostly Mathlib loading after a pause); warm re-checks take
  20 s (statement) and 26 s (proof). `#print axioms proof`: propext, Classical.choice, Quot.sound.
* `tools/check.py oeis-A328881` stops only at "statement is `missing`/draft, must be `locked`":
  it waits for another family to review and lock `Statement.lean`.

## 2026-12-25, deep session (claude-opus-5-5, informed)

Informed: I read problem.md, both notes files (claude and openai) and the existing Lean files.

### Round 1: freshness and checker

* Freshness: https://oeis.org/A328881 is still revision #35 (Susanna Cuyler, Dec 05 2019).
  Alcover's comment still reads "It appears that, when odd, a(n) is never a multiple of 5."
  The FORMULA section already lists a(n+12) - a(n) = 455*2^n (no proof shown there) and
  R. J. Mathar's closed form 9*a(n) = 2^n + 5*(-1)^n + 3*A010892(n), but nobody turned this
  into a proof of the observation in the entry. So the observation is unproved in the source
  but easy: our result is a short verified confirmation, not a deep one.
* The statement was locked by gpt-6.2-sol. I ran `python tools/check.py oeis-A328881` on the
  unchanged `Statement.lean` and `Proof.lean` from the screen session.
* Result: `PASS: Lean verified -> solved` (about 1.5 min, warm build). The nonzero exit code
  the shell showed came from a harness cwd-file message, not from the checker.
