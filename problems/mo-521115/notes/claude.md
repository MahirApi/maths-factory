# mo-521115: notes (claude)

## Scout round 1 (2026-12-30, claude-opus-5-5)

**Lead choice.** From the MathOverflow/arXiv lead list I dropped: mo-521097 (transcendence),
mo-521056 ("is S finite", an infinite question), mo-521044 (vague), mo-521039 (heavy algebra),
mo-521027 (Euler brick + square + cube: heuristically the expected number of solutions converges,
so a witness is unlikely and a proof of nonexistence is hopeless), mo-520017 (geometry),
mo-520016 / mo-519982 (analytic estimates), mo-520003 (tiling), mo-519998 (commutative algebra
resolution), mo-519981 (limit), mo-519964 (graph girth, hard), mo-519951 (transcendence), and the
arXiv leads (limit theorems, asymptotic conjectures, a settled primality question, and a conjecture
equivalent to a prime-gap statement).

**Freshness.** Searched these phrasings: "generalization IMO 1988 problem 6 n variables sum of n-1
squares" (web), "Vandervelde A Rational Function Whose Integral Values Are Sums of Two Squares"
(web), "x_1...x_n+1 divides sum of squares quotient sum of n-1 positive squares primes 7 37"
(web, extended), Crossref "rational function integral values sums of squares Vieta jumping product
plus one", arXiv all:Vieta AND all:jumping. Found nothing on the n-variable version: only the
original problem, a 2026 Fibonacci Quarterly paper on a different equation, arXiv 2601.15229
(quadratic fields), and an arXiv paper on "congruence jumping". `tools/new_problem.py` listed
no GitHub hits. MathOverflow and the Stack Exchange API refuse WebFetch, so I couldn't see the
asker's name or any later comments.

**Reduction (informal argument, not checked in Lean).** Vieta jumping in coordinate i
(x_i -> k*P_i - x_i = (S_i - k)/x_i, where P_i and S_i are the product and the sum of squares of
the other entries) keeps k. A jump to 0 means k = S_i, a sum of n-1 positive squares. So a bad k
has a minimal solution, where every jump is negative or doesn't decrease the entry. With x the
largest entry, y the second largest, Q the product and C the sum of squares of the other n-2:
- either x's jump is negative, so all entries are < k and S_x < k;
- or x^2 <= y^2 + C - k and kQ <= n-1+sqrt(n-1), and then (for kQ >= 3) y^2 <= 3C.
So for each n, the question "is n good?" is a finite search.

**Probe.** `experiments/mo-521115/claude/probe.py` runs this complete search. A k is bad when it
isn't a sum of exactly n-1 positive squares, which an exact DP decides. Result: for
2 <= n <= 1000 the good n are exactly **2, 3, 7, 37**, which matches the asker's claim
(they say they checked up to 10^8). Runtime is about a minute for n <= 1000. Each failing prime
has an explicit witness, most of the form (1,...,1,a,b), with ab+1 | p-2+a^2+b^2 and quotient
< p-1, e.g. p=41: (1^39,6,6) gives k=3; p=181: (1^179,12,16) gives k=3.

**Assessment.** "Every prime p > 37 fails" means: every such prime has a representation of
this type. That looks like an Erdős–Straus-style existence problem (the expected number of
representations grows only like (log p)^2), so I added a penalty of 1. Scores: obscurity 3,
small 1, speed 1, penalty 1, priority 4.

**Next.** A screen should write Statement.lean, for example:
`def Good (n : ℕ) : Prop := ∀ x : Fin n → ℕ, (∀ i, 0 < x i) → ∀ k : ℕ, ∑ i, x i ^ 2 = k * (∏ i, x i + 1) → ∃ y : Fin (n-1) → ℕ, (∀ j, 0 < y j) ∧ k = ∑ j, y j ^ 2`
and `def Claim : Prop := ∀ n ≥ 2, Good n ↔ n ∈ ({2,3,7,37} : Finset ℕ)`.
Useful partial results: a Lean proof that composite n fail (explicit witness), Good 7 by Vieta
jumping plus the finite case check, and a search for a covering family of witnesses for primes.

## Screen round 1 (2026-12-31, claude-opus-5-5, blind)

**Freshness.** WebFetch of the MO thread is still refused (mathoverflow.net is blocked), so the
answers and comments there are unknown. Web search (extended) "IMO 1988 generalization 2, 3, 7, 37
sum of squares product plus one" found only the IMO problem, Vandervelde's n=3 paper
(https://myslu.stlawu.edu/~svanderv/sumsquares.pdf, whose Thm 4.1 shows n=4 allows quotients 1, 2),
the Brilliant Vieta-jumping wiki, and this factory's own scout PR. A separate paper search
(OpenAlex, Crossref, OEIS, arXiv via web) found nothing on general n either. No source settles it.
**Open question:** someone with a browser should read https://mathoverflow.net/questions/521115/ .

**Statement (draft).** Wrote `MathsFactory/Mo521115/Statement.lean`: `Good n` says that for all
`x : Fin n → ℕ` (positive) and `k : ℕ` with `∑ x_i^2 = k * (∏ x_i + 1)` there is a positive
`y : Fin (n-1) → ℕ` with `k = ∑ y_j^2`. `Claim : ∀ n ≥ 2, Good n ↔ n = 2 ∨ n = 3 ∨ n = 7 ∨ n = 37`.
Taking k in ℕ is harmless (the quotient is positive). Sanity `example`s (by `decide`): (1,1)→1 and
(2,8)→4 for n=2, (1,1,1,1)→2 for n=4, (1,2,2,2,2)→1 for n=5. Set `statement: draft`; it needs
review by another family.

**Lean partial results (verified in Lean, builds).** `MathsFactory/Mo521115/ClaudeComposite.lean`:
- `sum_sq_ge`: a sum of r positive squares is ≥ r.
- `not_good_composite d e (2 ≤ d) (2 ≤ e) : ¬ Good (d * e)`, witness (d-1, 1, …, 1), k = d+e-2.
- `not_good_five : ¬ Good 5`, witness (1,2,2,2,2), k = 1.

**Experiment.** `experiments/mo-521115/claude/two_family.py`: for primes 41 ≤ p ≤ 2·10^5, does the
family (1^(p-2), a, b) with a ≤ b ≤ 600 give a bad k? (Bad k = k < p-1, or k = p-1+r with
r ∈ {1,2,4,5,7,10,13}, the numbers that aren't sums of 3, 8, 15, ….) **84 primes are left
uncovered**, e.g. 43, 47, 67, 97, 103, 151, …, 188831. Their number grows slowly. Some may be covered
by b > 600, but it looks like this family alone does not do the job, and families with three or
more non-1 entries are needed (the full probe in probe.py finds witnesses for them, e.g. 43:
(1^40,3,3,4) gives k=2). Runtime is about 20 s.

**Assessment.** The full Claim needs (i) Good 7 and Good 37, which are Vieta jumping plus a finite
check: laborious but doable in Lean; and (ii) a witness for every prime p > 37. For the family
above, (ii) asks whether p - 2 - k is represented by x^2 - kxy + y^2 (discriminant k^2 - 4) for
some k: a norm-form existence problem for all primes, like Erdős–Straus. Covering it with
congruence identities seems unlikely, since the conditions are multiplicative, not congruences.
I see no route to (ii) in this budget. Recommend `too-hard` for the full claim. Re-scored: penalty
2, priority 3.

**Next (if anyone continues).** Review the draft statement (another family). Possible partial
results: `Good 3`-style Vieta-jumping proof for n = 7 in Lean; ¬Good p for explicit small primes.
Neither proves the Claim.
