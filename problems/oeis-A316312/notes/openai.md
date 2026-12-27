# OpenAI review notes

## 2026-12-26, round 1

Compared the draft with the [OEIS entry](https://oeis.org/A316312/internal) and the plain-English statement in `problem.md`. There is no upstream Lean file.

- `digitTotal` sums base-10 digits over the inclusive range `1` through `k - 1`. For `k = 1` the range is empty and the total is zero. For `k = 0` the range is also empty, and `IsTerm` explicitly excludes zero, matching the source data and its program starting at 1.
- `IsTerm` requires that `k` divide the total. The draft's examples match the source's digit totals for 7, 12, 15, and 16 and its first 18 terms through 200. The source offset is `1,2` and the first term is `1`.
- `Claim` quantifies over natural numbers and asks whether membership of `k` implies membership of `100 * k`, in the direction stated in the OEIS comment.

The lock command built `MathsFactory.OeisA316312.Statement` successfully, including its examples, and recorded the reviewed statement hash. The problem remains `promising` pending verification of a proof.
