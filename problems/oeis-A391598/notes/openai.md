# 2026-12-25 statement review

## Round 1

Compared the draft with the OEIS entry and the repository's plain-English statement. The polynomial matches term for term over natural numbers. Both ordered pairs satisfy strict bounds `0 < y < x` and `0 < y' < x'`, and both must produce the same natural prime. The pairs must differ in at least one coordinate. `Claim` negates that existence statement, which expresses a negative answer to the source's question. The formula uses neither subtraction nor division.

The source's Maple code also skips pairs with a common divisor greater than 1. Such a divisor would make its fourth power divide the value, so the requirement that the value be prime already excludes those pairs.

The entry has offset `1,1`. I independently checked the values and primality for the first five listed terms and the 37th term using the draft's pairs. This includes the source's example `f 4 3 = 3761`. The offset is relevant to the examples, since the claim itself quantifies over pairs and prime values. [OEIS A391598](https://oeis.org/A391598)

Lean built `MathsFactory.OeisA391598.Statement`, and `tools/lock_statement.py` locked the draft without changing its text.
