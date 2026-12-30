# oeis-A393813: correction of the results page

Outcome: already-solved. The status stays `solved`, because the gate never changes a verified result; the owner may want to set it to `already-solved`.

Settled in print long before this problem was added (2026-12-29); neither paper names the sequence:
- T. van Ravenstein, "Optimal Spacing of Points on a Circle", Fibonacci Quarterly 27.1 (1989), 18-24,
  https://www.fq.math.ca/Scanned/27-1/vanravenstein.pdf: Theorem 1 and equation (4). With N = n+1 points and
  u_2 = A, the largest odd-index Fibonacci number <= n, Suc(m) = m + A for 0 <= m < N - A; m = n - A gives
  Suc(n - A) = n, so a(n) = n - A, and both halves of the formula follow.
- B. Herrmann, "The Golden Sequence", Fibonacci Quarterly 52.1 (2014), 66-68,
  https://www.fq.math.ca/Papers1/52-1/HerrmannGolden.pdf: Theorem 2.3(a) is the a(n) = 0 half.
Our Lean proof is a second, independent proof, not a new result. The "Freshness" notes below are superseded.

Changed: `results/oeis-A393813.md` and the claude notes. The Lean files are unchanged.
