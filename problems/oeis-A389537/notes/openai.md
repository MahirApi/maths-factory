# OEIS A389537

## 2026-12-24 · Blind screen · Round 1

The freshness check found a prior proof. The [OEIS entry](https://oeis.org/A389537)
starts at index 1 with coefficient 1 and gives the equation A(A(x) − x) = A(x)².
The indexed OEIS page still calls the residue rule a conjecture. There is no
formal-conjectures upstream for this entry. A search of the
[Erdős problem data](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml)
found no A389537 reference.

Searching for A389537 with “solved”, “proof” and “counterexample” led to
[TrureTuring's proof outline, Theorems 1.6–1.8](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S1/Recurrence/Invariants/AlternatingDyadicReversionModFour.html).
I compared the [Lean source at 975cf99](https://github.com/the-omega-institute/trureturing/blob/975cf99c6d4d87f1ed8a2fbd64c210fc8c5e3a52/D5/S1/Recurrence/Invariants/AlternatingDyadicReversionModFour.lean)
with OEIS. The results `generating_equation` and `generating_unique` identify
the unique integer series with constant term 0, linear coefficient 1 and the
required equation. For every n > 2, `hanna_conjecture` proves residue 2
modulo 4 exactly at n = 3·2^k for natural k (including zero), and residue 0
exactly at all other such indices. Both cases match.

The key step is that adding twice a series leaves its square unchanged
modulo 4. Applying this to the compositional inverse gives A(x) modulo 4
as x + x² plus twice the series supported at 3, 6, 12, 24, … .

Outcome `already-solved`. This is external proof evidence. I did not run
the external Lean project or claim a local verification. Screening stopped
at the freshness check.
