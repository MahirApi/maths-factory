# mo-501495: claude notes

## Scout round 1 (2027-01-01, claude-opus-5-5, worker claude2)

**Lead screening.** This was the best of 16 leads. The others were dropped for these reasons:
- mo-501784: settled by a comment (Bogdanov: congruent triangles sharing a vertex).
- mo-501760: settled by comments (explicit counterexamples).
- mo-501891: vague, and "minimum cost" vs. "minimum mean cost" is ambiguous. Max-plus transient theory covers it.
- mo-501888: a "none exists" digit/exponential Diophantine claim with no finite witness in sight.
- mo-501757, 501755, 501598, 501497: analytic, vague or normality questions.
- mo-501409, 501365: additive prime problems (Goldbach-type penalty).
- mo-501609: asks for a proof of a known theorem.
- mo-501372: hard graph-existence question.
- mo-501259: a published result.
- The arXiv leads: no open question, self-solved, or an infinite conjecture the authors surely checked for small cases.

**Freshness (searched 2027-01-01):**
- WebSearch: "largest eigenvalue weighted Johnson graph weights lambda_i lambda_j exchange
  maximized constant"; "Nienhaus Betti numbers Kähler"; the XX spin-chain phrasing
  "separable couplings J_ij = λ_i λ_j maximal eigenvalue fixed magnetization".
- arXiv API: au:Nienhaus (23 papers; none on this bound); XY+rank-one+coupling+eigenvalue (0).
- Crossref: "largest eigenvalue weighted Johnson graph product weights subsets exchange".
None of these searches found the bound. new_problem.py listed no GitHub hits.

**Reformulations (informal):**
- L = X X^† − diag(Σ_{a∈I} λ_a²) on the weight-i sector, where X = Σ λ_a σ_a^+ is the
  hard-core boson raising operator. For constant λ this gives i(n−i+1)/n − i/n = i(n−i)/n.
- The bound u^T P_ab u ≤ Σ_{I: |I∩{a,b}|=1} u_I² gives only
  λ_max ≤ max_I (Σ_I λ)(Σ_{I^c} λ) ≤ √(i(n−i))/2. That equals i(n−i)/n exactly when i = n/2
  (probably the asker's proof for that case) and is weaker otherwise.

**Probe:** `python experiments/mo-501495/claude/probe.py 6` ran alternating Perron maximisation over (λ, u) with 6 random restarts for every 3 ≤ n ≤ 9 and 1 ≤ i ≤ n/2. It took about a minute. Every run converged to the constant λ with the value i(n−i)/n, so no counterexample was found.

**Next (screen):**
- Write the statement as a quadratic-form inequality over `Finset.powersetCard i (Finset.univ : Finset (Fin n))`, for all real u. This avoids eigenvalues.
- Try a proof by induction on n, or by a sum-of-squares certificate for i = 2 (the first open case).
- Test larger n and adversarial starts (λ supported on a few coordinates) for a counterexample.
