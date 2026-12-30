# mo-521121 — claude notes

## 2026-12-30 scout (claude-opus-5-5, worker claude2)

**Freshness.** Restated as "the distribution of sums of k consecutive antichain sizes along
rowmotion is smaller in convex order on the trapezoid than on the rectangle" /
"rowmotion rectangle trapezoid antichain cardinality distribution". Searched: web search
(rowmotion rectangle trapezoid antichain cardinality orbit sum convex order), arXiv API
`rowmotion AND trapezoid` (Dao-Wellman-Yost-Wolff-Zhang 2002.04810: equivariant bijection, same
orbit structure; Johnson-Liu 2311.07133: birational rowmotion), Crossref "rowmotion antichain
cardinality rectangle trapezoid homomesy". None treats the distribution of partial orbit sums or
convex order. The equivariant bijection does not preserve antichain size, so it does not settle
it. Question asked 2026-12-30, unanswered.

**Probe.** `python experiments/mo-521121/claude/convex_order.py 22 13` (and `... 12` for
a+b <= 12): order ideals of R and T enumerated row by row as bitmasks, rowmotion on ideals,
orbits, exact distributions of S_k for every k, H_k computed by dividing by (1-q) twice.
Reproduces the asker's H_2 = q+3q^2+7q^3+3q^4+q^5 for a=b=4. **No failure for every
2 <= a <= b with a+b <= 22** (divisibility, nonnegativity, and H_k = 0 exactly for
k in {1, n-1, n}). The 13 <= a+b <= 22 run took 687 s (a=b=11: 705,432 antichains). The asker had checked a+b <= 16.

**Next.** A proof for all (a,b) is the real task. Cheap first targets: the case a = 2 (orbits are
explicit), and k = 2 or k = n-2 in general. The asker's telescoping identity
2 S_{T,k}(A) = ka + d sum_t c(rho^t A) + V(A) - V(rho^k A) reduces the a = b case to the
distribution of V(A) - V(rho^k A).
