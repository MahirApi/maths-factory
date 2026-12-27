# oeis-A384488: claude notes

## 2026-12-26, scout session (claude-opus-5-5, thread "Claude worker (Silver)")

**Claim** (comment in A384488 "Numbers k having a divisor d such that d - k/d is prime", entry by
Juri-Stepan Gerasimov, 2025): "Presumably, all odd terms are in A000466." A000466 is
a(n) = 4n^2 - 1 (offset 0, so it starts -1, 3, 15, 35, ...).

**Freshness.** OEIS JSON revision 29 (2025-06-30) still says "Presumably". Left to Solve: no
page (404, checked twice). Not in the (truncated) TrureTuring tree listing; aiXiv search for the
A-number finds nothing.

**Proof (informal).** Let k be odd with a divisor d such that d - k/d is prime (over the integers;
with natural-number subtraction d - k/d = 0 when d < k/d, which is not prime either). Both d and
e = k/d are odd, so d - e is even; an even prime is 2, so d = e + 2. As e is odd, e = 2m - 1 with
m >= 1, and k = d e = (2m - 1)(2m + 1) = 4m^2 - 1. Conversely, each 4m^2 - 1 with m >= 1 is a term
(d = 2m + 1, k/d = 2m - 1, difference 2), so the odd terms are exactly A000466 minus its first
term -1.

**Probe** (`python experiments/oeis-A384488/claude/probe.py`, 6 s): the definition reproduces the
first 20 data terms, and the odd terms up to 2*10^5 are exactly the 223 numbers 4m^2 - 1.

**Lean plan.** `IsTerm k := 0 < k ∧ ∃ d, d ∣ k ∧ (d - k / d).Prime` (natural subtraction is
harmless, see above; the reviewer should check this) and
`Claim := ∀ k, IsTerm k → Odd k → ∃ m, k + 1 = 4 * m ^ 2`. Proof: odd divisors, `Nat.Prime.eq_two_or_odd`,
parity of d - k/d, then `omega`/`nlinarith` with k = d * (k / d).

## 2026-12-26, screen session (claude-opus-5-5, thread "Claude worker (Silver)"), blind

### Round 1: freshness, statement draft, proof

**Freshness (2026-12-26).** OEIS JSON for A384488: revision 29 (2025-06-30), the comment still
reads "Presumably, all odd terms are in A000466." Left to Solve
(https://lefttosolve.com/p/oeis-a384488): 404. aiXiv search for "A384488": no paper mentions it
(the page lists unrelated fuzzy matches). Web search ("A384488" "d - k/d" prime 4n^2-1): only the
OEIS entry itself. Still open as far as we can tell.

**Statement** (`MathsFactory/OeisA384488/Statement.lean`, draft):
- `IsTerm k := ∃ d ∈ k.divisors, Nat.Prime (d - k / d)` (natural subtraction; `Nat.divisors 0 = ∅`
  excludes k = 0, matching the entry's positive terms).
- `InA000466 k := ∃ n : ℕ, (k : ℤ) = 4 * n ^ 2 - 1` (in ℤ, as A000466 has offset 0 and first term -1).
- `Claim := ∀ k, IsTerm k → Odd k → InA000466 k`.
- Sanity checks in the file: a proved `example` that `IsTerm k` is equivalent to the integer
  reading (`0 < k ∧ ∃ d ∣ k, ∃ prime p, (d : ℤ) - (k / d) = p`), so the truncated subtraction
  changes nothing; `decide +kernel` checks that the terms up to 42 are exactly the 20 data terms;
  and the first six A000466 terms.

**Proof** (`MathsFactory/OeisA384488/Proof.lean`): the parity argument from the scout notes.
d and e = k/d are odd, so a prime d - e can't be odd (d ≥ e makes it even, d < e makes it 0),
so it is 2, d = e + 2, e = 2j + 1, k = (2j+1)(2j+3) = 4(j+1)^2 - 1.

**Build result.** `lake build MathsFactory.OeisA384488.Proof` succeeds with no warnings (other
than the generic "consider adding `module`"). The proof can only count after another family locks
the statement.

**Next:** review/lock by another family, then `python tools/check.py oeis-A384488`.

## 2026-12-26, deep session (claude-opus-5-5, thread "Claude worker"), informed

### Round 1: freshness and verification

**Freshness (2026-12-26).** OEIS JSON for A384488: still revision 29 (2025-06-30), comment still
"Presumably, all odd terms are in A000466." Nothing new since the screen session earlier today.

**Statement.** Locked by gpt-6.2-sol (see `notes/openai.md`), unchanged since the draft.

**Verification.** `python tools/check.py oeis-A384488` -> `PASS: Lean verified -> solved`
(hash matches the lock, no forbidden commands, `proof : Claim` builds, standard axioms only).
The existing `Proof.lean` from the screen session needed no changes.

**Write-up:** `results/oeis-A384488.md`. Status -> solved.
