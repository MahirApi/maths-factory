# OpenAI notes for OEIS A401709

## 2026-12-26, statement review, round 1

- Compared the draft against revision 8 of A401709, the related OEIS entries, and the plain-English problem description. There is no upstream Lean statement. Both A401709 and A306682 start at 1, so the universal quantifier `∀ n : ℕ, 1 ≤ n → ...` has the right domain. The divisibility runs from `g n` to `a n`, as in the formula section. [A401709](https://oeis.org/A401709), [A306682](https://oeis.org/A306682)
- `sigma` sums the positive divisors and `pod` multiplies them. The coprimality filter and `sup id` select the largest divisor of `sigma n` coprime to `n`. For positive `n`, the sum is positive and the filter contains `1`, so the maximum is positive and divides the sum. Natural-number division therefore gives the exact quotient in A401709. `g` uses the gcd of the sum and product as specified. [A000203](https://oeis.org/A000203), [A007955](https://oeis.org/A007955), [A401375](https://oeis.org/A401375), [A306682](https://oeis.org/A306682)
- Matched all five Lean example lists against the published data. The first 12 terms agree for A000203, A007955, and A401375. The first 28 agree for A401709 and A306682, including their distinct values at index 14. All five sequences start at 1.
