# mo-515696: claude notes

## Scout, 2026-12-31 (claude3, claude-opus-5-5)

**Source.** MathOverflow 515696 (John C, 2026-10-03). Read from the lead text fetched from the MO
API: 144 views, no answer, no comments. The question contains the z = 2 conjecture and a more
general boxed question for any rational z. Only the z = 2 conjecture was added.

**Restatement.** C_k(A,B) = sum_j (-1)^j C(A,j) C(B,k-j) is the binary Krawtchouk polynomial
K_k(A; N) with N = A+B. The claim says that every integral zero, put in the reduced form
A <= k <= N/2, has A <= 8 or N - 2k <= 8.

**Freshness (2026-12-31).** Searched as "integral zeros of binary Krawtchouk polynomials" and
"coefficient of x^k in (1-x)^A(1+x)^B vanishes".
- WebSearch, Crossref ("integral zeros Krawtchouk polynomials") and arXiv API
  (Krawtchouk+integral+zeros) found these:
  - Habsieger and Stanton, "More zeros of Krawtchouk polynomials" (Graphs Combin. 1993,
    doi 10.1007/bf02988302; PDF www-users.cse.umn.edu/~stant001/PAPERS/krhab.pdf), read in full.
    In their notation t = N - 2n (n is the degree). They solve t <= 8 by Pell equations (five
    families, with t = 4, 5, 6, 8) and leave t > 8 unsolved ("The solutions are not given"). The
    non-family zeros for N <= 700 are (4,715,1521), (4,7476,15043), (5,22,67), (5,28,67),
    (5,133,289) and (6,155,345). All have degree <= 6, so the MO minimum is <= 8. They have no
    conjecture of this form.
  - Chihara and Stanton 1990, Krasikov and Litsyn JCTA 1996 (nonexistence conditions), and Stroeker
    (degrees 6 and 7, all zeros). The Alenezi MPhil thesis (Brunel, supervised by Krasikov) covers
    degrees 4 to 7 and a different conjecture, about P_{m^2}^{(m^2)}. arXiv 2611.08518 (Heo-Kiem
    problem, quantum range criterion) solves families with small m.
  - arXiv 2405.18895 ("On universal sign patterns") covers coefficients x^1..x^5 of (1-x)^m(1+x)^n.
    These are small-degree cases only.
- None of them states or settles the "min <= 8" claim. new_problem.py listed no GitHub hits.

**Probe** (`experiments/mo-515696/claude/search.py`). For each N, it runs the three-term
recurrence in k for all x = A at once, modulo 2^61-1 and 2^31-1, and rechecks candidates
exactly with binomials.
- Every N in [18, 2000], with 9 <= A <= k <= (N-9)/2: **no zero**. This took two background runs
  of about 10-20 minutes each.
- Sanity check: with threshold 8 and N <= 200 it finds exactly (A,B,k) = (19,113,62).
- The asker had searched A <= 300, B <= 1000. Chihara-Stanton listed all zeros for N <= 700.

**Ideas for the screen.** Push the search to N ~ 5000 with a faster scheme. Fix t = N - 2k for
t = 9..40: the equation becomes a polynomial in x of degree floor(t/2) (Habsieger-Stanton (2.1)).
Search n up to 10^6 or more for each t by exact root testing of that polynomial in x (rational
root theorem on the scaled polynomial). A proof is out of reach (integer points on curves of
growing genus), so keep the status at low priority unless a zero turns up.
