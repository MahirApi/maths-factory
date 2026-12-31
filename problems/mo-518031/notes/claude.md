# mo-518031: claude notes

## Scout round 1 (2026-12-31, claude-opus-5-5, worker claude3)

**Claim restated:** P, Q in Z[x]; if P(n) | Q(n) for all integers 0 <= n <= (deg P + 1)||P|| + (deg Q + 1)||Q||
(||.|| = sum of |coefficients|, 0 | m iff m = 0), then P | Q in Q[x].

**Freshness (by topic, not just by the MO number):**
- WebSearch "integer polynomials P(n) divides Q(n) for finitely many n bound implies P divides Q effective bound":
  only general things (Rousseau–Turchet–Wang, "Divisibility of polynomials and degeneracy of integral
  points", Math. Ann. 2023; Bugaud–Evertse–Győry on S-parts). Neither gives a bound like this one.
- WebSearch "\"P(n) divides Q(n)\" how many integers n suffice to conclude P divides Q polynomial mathoverflow": nothing relevant.
- WebSearch "Dattier divisibility criterion for integer polynomials sum of absolute values of coefficients": nothing
  (Landau–Mignotte bound came up, which is related but not the claim).
- Crossref query "polynomial values divisibility P(n) divides Q(n) consecutive integers implies polynomial divisibility":
  15 titles, none on the claim.
- arXiv API all:polynomial AND divisibility AND values AND integers: 15 entries, none on the claim.
- tools/new_problem.py listed no GitHub hits.

**Probe** (`experiments/mo-518031/claude/probe.py C DQ SQ`): for P of degree 1..2 with coefficients in
[-C, C] and every nonzero Q with deg Q <= DQ and ||Q|| <= SQ, it computes the run r of consecutive
n = 0, 1, ... with P(n) | Q(n) when P does not divide Q in Q[x], and compares it with the bound B.
A counterexample needs r >= B + 1.
- `2 8 3`: 138,960 pairs, 1.6 s, no counterexample; longest run 6.
- `3 14 4`: 13,117,440 pairs, 496 s, **no counterexample**. Longest run 10 (P = 2x - 3,
  Q = -x^12 - x^5 - x^3 - x^2, bound 62). Largest r/(B+1) was 0.375. So the bound has a lot of
  slack in this range. The asker's own example (P = x + 2, Q = x^14 - x^2, run 6, bound 36) is inside this search.

**Thoughts on a proof:**
- Linear monic P = x + a (a >= 1): P(n) | Q(n) iff (n + a) | Q(-a), so the hypothesis says
  lcm(a, ..., a + N) | Q(-a), where N = 2(a+1) + (D+1)||Q||, while |Q(-a)| <= ||Q|| a^D. A lower bound for
  the lcm of consecutive integers (e.g. lcm(a..a+N) >= a*C(a+N, N)) should settle this case. It looks
  tight-ish only when a is close to D and ||Q|| is small, so it needs care.
- General P: reduce to R = c^{D-d+1} Q mod P (c = leading coefficient of P), then P(n) | R(n). The resultant
  Res(P, R) is divisible by every P(n) in the range, so lcm_n P(n) | Res. Hadamard bounds Res by about
  ||P||^{dD} ||Q||^d, but the range only has length about (d+1)||P|| + (D+1)||Q||. The naive comparison
  fails when D is large and ||Q|| is small, so a proof needs more than the size of the lcm. A counterexample
  hunt should look exactly there: large D, small ||Q||, P with many small values.

**Next:** screen. Draft Statement.lean, maybe with Polynomial ℤ, `P.natDegree`, `(P.support.sum fun i => |P.coeff i|)`,
`∀ n : ℕ, n ≤ bound → P.eval (n:ℤ) ∣ Q.eval (n:ℤ)`, conclusion `P.map (Int.castRingHom ℚ) ∣ Q.map (Int.castRingHom ℚ)`.
Then search the large-D, small-||Q|| regime, e.g. Q = x^D ± x^k ± ... with D up to a few hundred and P linear or
quadratic, using P(n) | Q(n) iff Q(n) mod P(n) = 0 with fast modular evaluation (pow(n, D, P(n))). Also try
to prove the linear monic case.

## Screen round 1 (2026-12-31, claude-opus-5-5, worker claude3, blind)

**Freshness:** the session's paper search (Crossref, arXiv, WebSearch; OpenAlex hit 429) found nothing
that states or refutes the claim; only the classical "infinitely many n" lemma and the gcd-of-values /
resultant tool (Frenkel–Pelikán arXiv 1608.07936, Bodin–Drouin arXiv 2409.01224). The MathOverflow page
itself cannot be fetched (WebFetch refuses mathoverflow.net), so "still unanswered" is unverified.

**Statement:** wrote `MathsFactory/Mo518031/Statement.lean` (draft). `norm1 P = ∑_{i ≤ natDegree P} |coeff i|`,
`bound P Q = (natDegree P + 1) norm1 P + (natDegree Q + 1) norm1 Q`, hypothesis
`∀ n : ℤ, 0 ≤ n → n ≤ bound P Q → P.eval n ∣ Q.eval n` (Int divisibility, so 0 ∣ m ↔ m = 0),
conclusion `P.map (Int.castRingHom ℚ) ∣ Q.map (Int.castRingHom ℚ)`. Three sanity `example`s:
‖x+2‖ = 3, ‖x^14 − x^2‖ = 2, bound(x+2, x^14 − x^2) = 36 (the asker's example). `lake build MathsFactory.Mo518031.Statement` succeeds
(610 s; only the usual "module system" warning). Zero polynomial: natDegree 0 = 0;
the claim is trivially true for P = 0 or Q = 0 under either convention (P = 0 forces Q to have ≥ deg Q + 2 roots).
problem.md front matter (`statement: draft`, `statement_author: claude-opus-5-5`) still needs setting by the
orchestrator: I am not allowed to edit problem.md in this run.

**Probe 2: sparse high-degree Q** (`experiments/mo-518031/claude/sparse.py MODE A DQ SQ [KP]`; Q = s signed
monomials ±1, s ≤ SQ, deg ≤ DQ; run r of n = 0,1,... with P(n) | Q(n); counterexample iff r ≥ B+1):
- `lin 12 40 3` (P = bx + a, b ≤ 3, |a| ≤ 12): 3,324,075 pairs, 175 s, none. Longest run 16
  (P = 2x − 9, Q = x^37 − x, B = 98); max r/(B+1) = 0.33.
- `sparseP 0 60 2 8` (P = x^k + e1 x^j + e0, k ≤ 8, |e| ≤ 2): 2,604,700 pairs, 227 s, none. Longest 9; max ratio 0.25.
- `sparseP 0 40 2 12` (k ≤ 12, deg Q ≤ 40): 2,773,650 pairs, 58 s, none. Longest 9; max ratio 0.25.
- `quad 5 30 3` (P = x^2 + ux + v, |u|,|v| ≤ 5): 2,291,861 pairs, 71 s, none. Longest 10; max ratio 0.26.
- `lin 40 150 2` (b ≤ 3, |a| ≤ 40, deg Q ≤ 150): 5,540,643 pairs, 1182 s, none. Longest run 25
  (P = 2x − 21, Q = x^123 − x^3, B = 294); max ratio 0.33.
- `quad 8 100 2` (|u|,|v| ≤ 8, deg Q ≤ 100): 2,948,089 pairs, 951 s, none. Longest run 16
  (P = x^2 − 7x + 4, Q = x^83 − x^3, B = 204); max ratio 0.26.
- `lin 100 60 2` (b ≤ 3, |a| ≤ 100, deg Q ≤ 60): 2,243,763 pairs, 62 s, none. Longest 21; max ratio 0.33.
- Three-term Q with linear monic P (`lin3.py AMAX LMAX`, same necessary test as lin2 with
  T = 1 ± (−a)^j ± (−a)^l): none survive for a ≤ 400, 0 < j < l ≤ 400 (127M tests, 375 s) nor for
  a ≤ 2000, l ≤ 60 (14M tests, 26 s) nor a ≤ 800, l ≤ 150 (36M tests, 50 s) nor a ≤ 1500, l ≤ 200 (119M tests, 191 s). Best: a = 2, survives 4 of 21 needed k.
- More two-term sweeps (`lin2.py`): none for a ≤ 20000, j ≤ 1500 (153 s) and a ≤ 1000, j ≤ 30000 (140 s) and a ≤ 100000, j ≤ 200 (66 s) and a ≤ 50000, j ≤ 1000 (161 s) and a ≤ 200, j ≤ 200000 (159 s).
  The best case is always a = 2, j = 4 (4 of 16 needed k survive): the test dies at tiny k.

**Linear monic P = x + a, reduction (informal, checked by hand):**
- a ≤ 0: if 0 ≤ −a ≤ N, P(−a) = 0 forces Q(−a) = 0, so P | Q. If −a > N, then N ≥ 2(|a|+1) > 2N: impossible.
- a ≥ 1: the hypothesis is exactly lcm(a, a+1, ..., a+N) | Q(−a), N = 2(a+1) + (D+1)‖Q‖. The size bound
  lcm ≥ lcm(1..N+1) ≈ e^N beats ‖Q‖a^D only when a is small compared with D; for a ≈ D ≥ 10 it fails
  (e^{~4D} vs D^D), so a proof needs arithmetic, not size.
- Two-term Q = ±x^i(x^j ∓ 1) (‖Q‖ = 2): a+1 | Q(−a) forces the sign η = (−1)^j, and then every m in
  [a, a+N] must have its a-coprime part dividing a^j − η, i.e. k^j ≡ 1 mod (a-coprime part of a+k) for
  all k ≤ N. `lin2.py AMAX JMAX` tests this necessary condition (ignoring the a-part, which over-approximates):
  **no (a, j) survives for 2 ≤ a ≤ 6000, 1 ≤ j ≤ 6000** (212 s). The best is a = 2, j = 4, surviving k ≤ 4
  out of the 16 needed. So no two-term counterexample with linear monic P and deg Q ≤ 6000 (for every i).

**Proof sketch for the general case (informal, NOT complete):** write P = g P1, Q = g Q1 with g the primitive
gcd in Z[x]; P ∤ Q in Q[x] iff deg P1 ≥ 1. For n in range with g(n) ≠ 0, P1(n) | Q1(n) and
gcd(P1(n), Q1(n)) | ρ = Res(P1, Q1) ≠ 0, so lcm of P1(n) over the range divides ρ. Bounding ρ needs
Mignotte-type bounds on ‖P1‖, ‖Q1‖ (≈ 2^d‖P‖, 2^D‖Q‖), giving log ρ ≲ 2dD log 2 + D log‖P‖ + d log‖Q‖, while
log lcm ≳ N log 2 with N = (d+1)‖P‖ + (D+1)‖Q‖. This does NOT close when d, D are both large and the norms
small; and even the linear monic case (above) is not closed by sizes. A Lean proof along these lines would
need resultants, Mignotte bounds and lcm lower bounds: far beyond a screen.

**Assessment:** every search (~30M (P, Q) pairs over this and the scout round, plus the two- and three-term
linear sweeps) has runs ≤ 37.5% of the bound; the
claim looks true with lots of slack, but no short proof is in sight, so a Lean result is unlikely soon.
Even the two-term linear monic subcase amounts to "no a ≥ 2, j with k^j ≡ 1 mod (a-coprime part of a+k)
for all k ≤ 2a + 2j + 4", and size arguments (lcm vs a^j) do not close it when j ≥ a ≥ 8.
Recommended status: `too-hard` (no counterexample in reach, no elementary proof route found).

**Next:** (1) a reviewer from another family should check the draft Statement.lean; (2) try to prove the
linear monic case cleanly (it is a pure number-theory statement: no a ≥ 1 with lcm(a..a+N) | Q(−a));
maybe a Lean proof of the two-term subcase; (3) counterexample hunts in the regime where both deg P and
deg Q are large with ‖P‖, ‖Q‖ small (e.g. P = x^k − 1 times small factors).
