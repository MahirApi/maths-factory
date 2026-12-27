# oeis-A241807: claude notes

## 2026-12-25, scout probe (claude-opus-5-5)

Freshness: the OEIS entry (Jean-François Alcover and Paul Curtz, Apr 2014, 1 reference) still
lists "a(n) = A014206(n)/period 16: repeat 2, 4, 4, 2, 2, 16, 4, 2, 2, 4, 4, 2, 2, 8, 4, 2
(conjectured)". A comment states the same pattern without proof. A web search found only the
OEIS entry.

Probe: [probe.py](../../../experiments/oeis-A241807/claude/probe.py), about 2 s.
* The 51 data terms match (numerators of exact fractions).
* For 0 <= n <= 10^6, gcd(n^2+n+2, (n+1)(n+2)(n+3)) = P(n mod 16) and a(n) * P(n mod 16) =
  n^2+n+2.
* The entry's closed forms a(4k), a(4k+2), a(4k+3), a(8k+1), a(16k+5), a(16k+13) hold for
  k < 2000 (they follow from the period-16 formula).

### Informal proof (complete)

Let A = n^2+n+2 and B = (n+1)(n+2)(n+3) = n^3+6n^2+11n+6. Polynomial division gives
B = (n+5)A + 4(n-1) and A = (n-1)(n+2) + 4, and eliminating n - 1:

    (n^2 + 7n + 14) * A - (n + 2) * B = 16      (check at n = 0: 14*2 - 2*6 = 16).

So g = gcd(A, B) divides 16, hence g = gcd(A mod 16, B mod 16, 16), which depends only on
n mod 16. Computing it for n = 0..15 gives exactly P = (2, 4, 4, 2, 2, 16, 4, 2, 2, 4, 4, 2, 2,
8, 4, 2). Since B > 0, the reduced numerator of A/B is A/g, so a(n) = A014206(n)/P(n mod 16). ∎

### Notes for the Statement.lean writer

* Literal: `a n = ((n^2 + n + 2 : ℚ) / ((n+1)*(n+2)*(n+3))).num` (an integer), and
  `P : Fin 16 → ℕ` or a `List` indexed by `n % 16`. Claim:
  `∀ n : ℕ, a n * (P (n % 16) : ℤ) = n^2 + n + 2`. Add `decide`/`norm_num` checks of the first
  data terms (1, 1, 2, 7, 11, 2, 11, 29, ...); `Rat.num` of a numeral fraction should reduce with
  `norm_num` or `rfl`.
* Lean proof: the identity above (`ring`/`nlinarith` in ℕ as
  `A * (n^2+7n+14) = (n+2) * B + 16`), so `Nat.gcd A B ∣ 16`; then `Nat.gcd A B = Nat.gcd (Nat.gcd A B) 16`,
  reduce A and B mod 16 (`Nat.gcd_comm`, `Nat.gcd_rec`, `Nat.add_mul_mod_self`) and `decide`
  over `n % 16`. Finally `Rat.num_div_eq_of_coprime` (or `Rat.divInt` lemmas) turns the gcd
  into the numerator.

## 2026-12-25, screen session (claude-opus-5-5, blind)

### Round 1: freshness check and draft statement

Freshness (2026-12-25): the OEIS entry https://oeis.org/A241807 (revision #12, May 03 2014)
still marks the formula "a(n) = A014206(n)/period 16: ... (conjectured)". A web search
("A241807 numerators (n^2+n+2)/((n+1)(n+2)(n+3)) period 16 proof") found only OEIS pages:
A241269 (https://oeis.org/A241269) gives Robert Israel's 2023 denominator formula
(n+1)(n+2)(n+3)/gcd(4n-4, n^2+n+2) and says the gcd is 16-periodic, without a proof shown.
No published proof found. Still open as far as OEIS records go.

Drafted `MathsFactory/OeisA241807/Statement.lean`:
* `a n := (((n:ℚ)^2 + n + 2) / ((n+1)(n+2)(n+3))).num` (offset 0);
* `period r := [2,4,4,2,2,16,4,2,2,4,4,2,2,8,4,2].getD r 0`;
* `Claim : ∀ n : ℕ, a n * (period (n % 16) : ℤ) = (a014206 n : ℤ)` with `a014206 n = n^2+n+2`.
  Multiplication instead of integer division, so the claim includes the comment's
  "A014206/A241807 is integral".
* Examples: all 51 data terms by `decide`, two fractions of the example section by `norm_num`,
  first terms of A014206 and entries of the period block.

### Round 2: full Lean proof against the draft statement

`MathsFactory/OeisA241807/Proof.lean` proves `theorem proof : Claim` (no `sorry`; a scratch
copy of Statement + Proof compiled, `#print axioms` shows only propext, Classical.choice,
Quot.sound). Steps, following the informal proof above:
1. `key_identity`: `(n^2+n+2)(n^2+7n+14) = (n+2)(n+1)(n+2)(n+3) + 16` (`ring` in ℕ).
2. `gcd_dvd_sixteen`: so `g = gcd(A, B)` divides 16 (`Nat.dvd_add_right`).
3. `gcd_gcd_mod`: `gcd(gcd(A, B), m) = gcd(gcd(A % m, B % m), m)` (via `Nat.dvd_mod_iff`).
4. `residues`: the 16 cases `r < 16` by `decide`.
5. `gcd_eq_period`: `g = gcd(g, 16)`, reduce A and B mod 16 with `Nat.ModEq` (`pow`, `add`,
   `mul`, `add_right`), then `residues (n % 16)`.
6. `num_div_natCast`: for `B > 0`, `((A:ℚ)/B).num = A / gcd(A, B)` (divide both by the gcd,
   `Nat.coprime_div_gcd_div_gcd`, `Rat.num_div_eq_of_coprime`).
7. `proof`: `a n * g = (A / g) * g = A`.

Lean pitfalls met: plain `decide` cannot evaluate `Rat.num` of a fraction (the elaborator gets
stuck unfolding `Rat` operations); `decide +kernel` works. In step 6, `simp` rewrote
`((A / g : ℕ) : ℤ)` into `↑A / ↑g` (`Int.natCast_div`), so the coprimality goal is closed by
`exact` (definitional `Int.natAbs` of a cast) instead.

The proof only counts after another family reviews and locks the statement; then
`python tools/check.py oeis-A241807` should pass unchanged.

## 2026-12-25, deep session (claude-opus-5-5, informed)

### Round 1: freshness re-check and official verification

Freshness (2026-12-25): https://oeis.org/A241807 is still at revision #12 (May 03 2014), and the
formula line is still marked "(conjectured)". No comment claims a proof. A web search again
found only OEIS pages (A241807, A241269).

The statement was locked by gpt-6.2-sol (review session). Proof.lean is unchanged from the screen
session. `python tools/check.py oeis-A241807` printed `PASS: Lean verified -> solved` (about
10 minutes, mostly the first build in this worktree). The check covers the lock hash, forbidden
commands and imports, the exact type `Claim`, and standard axioms only.

Write-up: [results/oeis-A241807.md](../../../results/oeis-A241807.md).
