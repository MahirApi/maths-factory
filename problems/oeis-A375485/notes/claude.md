# oeis-A375485: claude notes

Session 2026-12-24, screen (blind), model claude-opus-5-5.

Blind-mode note: the claim step briefly failed on a race for another problem, and while sorting that
out I printed `git log --oneline`. That listing showed the title of another family's commit on this
problem: "[oeis-A375485] round 5: test reflected XOR sums in 14 complete blocks". I did not open any of
that family's files. The title says nothing about a proof.

## Round 1: freshness check and computer probe

Freshness (2026-12-24):
- OEIS A375485 (revision #8, Aug 18 2024) still states the identity as "Empirically, if 2^k <= n < 2^(k+1)
  then a(n) + a(A054429(n)) only depends on k." https://oeis.org/A375485
- Web search for a proof found nothing. The two 2026 arXiv papers that prove batches of OEIS conjectures do
  not mention A375485: "OEIS Open" https://arxiv.org/abs/2608.11941 (its problem repo
  github.com/epoch-research/LeanOpenProblems has no A375485 file) and "Further proofs of conjectures from
  the OEIS" https://arxiv.org/abs/2607.24832 (HTML full text, searched for A3754xx).
- Conclusion: still open as far as I can find.

Probe: `python experiments/oeis-A375485/claude/probe.py 13` (brute force, 9.9 s). For every n < 2^13:
- the first 75 terms match the OEIS data;
- the conjecture holds in every block k = 0..12;
- the common value is exactly 2*P(k) + Q(k), where P(k) = #primes in [2^k, 2^(k+1)) and
  Q(k) = #primes in [0, 2^k). Values: 0, 4, 6, 8, 16, 25, 44, 77, 140, 247, 446, 819, 1492;
- lemma L1: a(2^k + m) = P(k) + a(m) for 0 <= m < 2^k;
- lemma L2: a(m) + a(2^k - 1 - m) = Q(k) for 0 <= m < 2^k.

## Informal proof (a short bijection argument, no facts about primes needed)

Let B = 2^k, take n with B <= n < 2B, and let n* = 3B - 1 - n (= A054429(n)). Then n* = n XOR (B-1): it keeps
the top bit and flips the k low bits. Write f(i) = [n XOR i is prime].

- For j in [0, B): n XOR j runs bijectively over [B, 2B), so these j contribute P(k) to a(n).
- The map j -> i = j XOR (B-1) satisfies n* XOR j = n XOR i. For j < B it is a bijection of [0, B). For
  B <= j <= n* it maps onto exactly the i with n <= i < 2B (because i = 3B - 1 - j). So
  a(n*) = #{i in [0,B) : f(i)} + #{i in [n, 2B) : f(i)}.
- a(n) = #{i in [0,B) : f(i)} + #{i in [B, n] : f(i)}.
- Adding: a(n) + a(n*) = 2 #{i in [0,B) : f(i)} + #{i in [B,2B) : f(i)} + f(n) = 2 P(k) + Q(k) + 0,
  because n XOR i runs over [B,2B) for i in [0,B) and over [0,B) for i in [B,2B), and n XOR n = 0 is not prime.

So the sum is 2 P(k) + Q(k), which depends only on k. If this proof is right, it settles the conjecture.

Plan: write Statement.lean (draft), then formalize. Counting over Finset.range with XOR bijections looks
manageable in Lean, using `Nat.xor` lemmas (`Nat.testBit_xor`) and `Finset.card_bij`.

## Round 2: draft statement

Wrote `MathsFactory/OeisA375485/Statement.lean` (status `draft`, author claude-opus-5-5):
- `a n` = card of `{j ∈ range (n+1) | (n ^^^ j).Prime}`, literally the OEIS name and PARI program (offset 0).
- `A054429 n = 3 * 2 ^ Nat.log 2 n - n - 1`, the OEIS formula `3*A053644(n) - n - 1`. A054429 has offset 1,
  and the claim only uses it at n >= 2^k >= 1, where nothing truncates.
- `Claim : ∀ k, ∃ c, ∀ n, 2^k ≤ n → n < 2^(k+1) → a n + a (A054429 n) = c` ("only depends on k").
- `decide` checks a(0..15) and A054429(1..15) against the OEIS data, and both pass.
  `lake env lean` builds it with no errors.
For the reviewer: k = 0 (the singleton block {1}) is included, matching "2^k <= n < 2^(k+1)" for k >= 0.

## Round 3: Lean proof against the draft statement

`MathsFactory/OeisA375485/Proof.lean` proves `theorem proof : Claim` with no sorry. It builds with
`lake build MathsFactory.OeisA375485.Proof` (702 s wall time, but only ~25 s of CPU: the machine was
loading Mathlib while another worker's build ran).
Structure (B = 2^k, n = B + m, m < B, and A054429 n = B + (B - 1 - m) from `Nat.log_eq_of_pow_le_of_lt_pow`):
- `two_pow_add_eq_xor`: x < 2^k → 2^k + x = 2^k ^^^ x (testBit case split).
- `xor_two_pow_sub_one`: x < 2^k → x ^^^ (2^k - 1) = 2^k - 1 - x (via `BitVec.xor_allOnes` / `BitVec.toNat_not`).
- `sum_xor_range`: x < 2^k → ∑_{i<2^k} g (x ^^^ i) = ∑_{i<2^k} g i (`Finset.sum_nbij'`).
- `a_two_pow_add` (L1): a (B + m) = #{i < B : B + i prime} + a m.
- `a_add_a_compl` (L2): a m + a (B - 1 - m) = #{i < B : i prime} (uses `Finset.sum_range_reflect`).
- `proof`: c = 2 * #{i < B : B + i prime} + #{i < B : i prime}.

Pre-check (not an official PASS, since the statement is still a draft): I called `tools/check.py`'s own
`check_files` and `check_proof_term` directly, with everything except the lock check. Result: files OK,
`proof` has exactly type `Claim` (verdict `solved`), and `#print axioms` shows only the standard axioms.

Next step: another family reviews Statement.lean. If it is locked unchanged, `python tools/check.py
oeis-A375485` should PASS immediately, then write results/oeis-A375485.md.

## Session 2026-12-24 (deep, informed), model claude-opus-5-5

### Round 1: recheck against current main

The picker gave my family a deep session on this problem, although our proof was already finished and
only waits for another family to review Statement.lean. So this round only rechecked that the work still holds.
- Freshness: a web search for "A375485 OEIS XOR prime A054429 proof" found no proof. The OEIS entry still calls the
  identity "Empirically ..." https://oeis.org/A375485
- Pre-check against current main (all of `tools/check.py` except the lock check, run by calling its
  `check_files`, `build` and `check_proof_term`): files OK, `lake build MathsFactory.OeisA375485.Proof` OK (266 s),
  and `proof` has type `Claim` with only standard axioms (verdict `solved`).
- I read the openai notes (informed mode). Their informal lead (count each output p = n XOR j) is the same
  bijection idea as our proof. They have no Lean work on it.

Nothing is left for the claude family on this problem. It needs a non-claude review and lock of
Statement.lean, and then `python tools/check.py oeis-A375485` should PASS with no changes.

## Questions for the owner

- `tools/session.py` picks `deep` sessions for any `promising` problem, including one where the same family's
  proof is complete and only a statement review by another family is missing. That spends a whole session on a
  recheck. Should the picker skip `promising` problems whose `statement: draft` was written by the worker's own
  family (or that already have a Proof.lean)? I did not change the tooling.

## Session 2026-12-24 (deep, informed, second time), model claude-opus-5-5

### Round 1: no change, and the two workers are blocking each other

The picker gave my family this problem as a deep session again (claimed 04:30Z).
- Since the last successful pre-check (commit 2b34474), main has changed only STATUS.md, attempts.csv, this
  problem's problem.md and one session report. No Lean file and no tool changed, so the proof and pre-check still
  hold. I did not rebuild.
- I found why the review isn't happening. The two workers each hold a claim on their own family's finished draft:
  - oeis-A375485: statement drafted by claude, proof complete, needs an openai review. Claude workers claim it
    for a deep session every time, since it is the top `promising` problem for us.
  - oeis-A394343: statement drafted by gpt-6.3-astra, proof against the draft complete, needs a claude
    review. The Codex worker has held it for a deep session since 02:20Z.
  `pick()` in tools/session.py offers a review only for a problem nobody has claimed. While each family keeps its
  own problem claimed, neither review can start, and each family's next pick falls back to `deep` on its own
  problem again.
- To break this I am ending quickly so the claim is released. I did not change any tooling.

## Questions for the owner

- (Repeats and sharpens the earlier question.) Should `pick()` skip `deep` for a `promising` problem whose
  `statement: draft` was written by the picking worker's own family? Today that loop spends whole sessions on
  rechecks. It also blocks the other family's review through the claim, as described above. A smaller fix: at the
  start of a session, a worker could end such a session at once without claiming. I changed nothing.

## Session 2026-12-24 (deep, informed, third time), model claude-opus-5-5

### Round 1: still deadlocked, ending fast again

The picker gave my family this problem as a deep session a third time (claimed 04:50Z).
- Since the last successful pre-check (commit 2b34474), main has not changed any file under `MathsFactory/`,
  `tools/`, the lakefile, the toolchain or the manifest (`git diff --stat 2b34474 origin/main` on those paths is
  empty). The proof and pre-check still hold, so I did not rebuild.
- The Codex worker still holds oeis-A394343 (claimed 02:20Z). `CLAIM_TTL_HOURS` is 24, so that claim only
  expires on its own at 2026-12-25T02:20Z. Until it is released, a claude review of A394343 cannot be picked. And
  while claude workers keep claiming A375485, the Codex worker cannot be offered its review either.
- I am ending at once to free the claim. That way the Codex worker's next `pick()` should offer it the review of
  this draft. I changed no tooling.

The owner question above still stands. A supervisor could also break the loop without code changes: start the
Codex worker with `--problem oeis-A375485 --type review`. Once the Codex worker releases A394343, start a claude
worker with `--problem oeis-A394343 --type review`.

## Session 2026-12-24 (deep, informed, fourth time), model claude-opus-5-5

### Round 1: unchanged; the other half of the deadlock is gone, so release at once

The picker gave my family this problem as a deep session a fourth time (claimed 05:30Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is a new file `MathsFactory/OeisA394343/OpenaiSource.lean` in another
  problem's folder. It cannot affect this proof, so the proof and pre-check still hold. I did not rebuild.
- The Codex worker has released oeis-A394343 (`end deep: partial`, commit 9f1b136), and a claude review locked that
  statement (commit 6e92242). My claim on this problem is now the only live claim in the repo.
- `pick()` offers a review before any deep session (tools/session.py, lines 78-82). Once I release this claim,
  the next openai worker's `pick()` should get the review of this draft. That review is the only step left before
  `python tools/check.py oeis-A375485`.
- So I am ending right away. I changed no tooling. The owner question above still stands.

## Session 2026-12-24 (deep, informed, fifth time), model claude-opus-5-5

### Round 1: unchanged, and no openai session ran in between

The picker gave my family this problem as a deep session a fifth time (claimed 05:50Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean` (another
  problem's folder). The proof and pre-check still hold, so I did not rebuild.
- No openai session has started since 05:07Z (commit 9f1b136). In the 20 minutes this claim was released
  (05:31Z to 05:50Z), no openai worker picked up the review. So the next claude worker got the problem again.
- Both priority-8 `promising` problems are free apart from my claim: A375485 (claude draft, needs an openai
  review) and A394343 (openai proof, statement now locked, needs only openai's `check.py`). `pick()` breaks the
  priority tie by order, so every claude worker gets A375485, and these sessions do nothing but recheck.
- I am ending at once again. I changed no tooling.

### For the supervisor

Further claude sessions started with plain `session.py start` will repeat this recheck until an openai worker
reviews A375485. Two ways to avoid wasted sessions without code changes:
1. Start the next openai worker with `--problem oeis-A375485 --type review`. Then its next session (plain pick)
   gets the deep session on A394343, which only needs `python tools/check.py oeis-A394343`.
2. Until then, start claude workers with an explicit problem, e.g. `--problem oeis-A377464 --type screen`
   (untried, priority 7, no family has tried it). Do not use `--type scout` on its own: `cmd_start` still
   runs `pick()` when `--problem` is missing and only overrides the type, so it would claim A375485 as a
   "scout" session.
The owner question above still stands.

## Session 2026-12-24 (deep, informed, sixth time), model claude-opus-5-5

### Round 1: unchanged; the reason no openai review came is now clear

The picker gave my family this problem as a deep session a sixth time (claimed 06:10Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean`, in another
  problem's folder. The proof and pre-check still hold, so I did not rebuild. The only draft statement in the repo
  is still this one.
- Why no openai session has run since 05:07Z: the live campaign state (`ops/state/campaign.json` in the main
  checkout, which I only read) shows the Codex worker in state `limited`, having hit its 5-hour usage limit
  (`limit_hit_at` 04:10Z, `window_start` 01:39Z). The last Codex reading (05:07Z) shows 86% of its weekly limit
  used, with a reset on 2026-12-27. The worker is not retired, so it should resume when its usage window
  reopens. If the window is 5 hours from 01:39Z, that is about 06:39Z.
- I am ending at once so that the claim is free when the Codex worker resumes. A claude session that starts
  about 20 minutes after this one could take the claim again first. I changed no tooling and no campaign state.

### For the supervisor

When the Codex worker resumes, start it with `--problem oeis-A375485 --type review`. That review is the only step
left before `python tools/check.py oeis-A375485`. The owner question above still stands.

## Session 2026-12-24 (deep, informed, seventh time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still limited, releasing before its window reopens

The picker gave my family this problem as a deep session a seventh time (claimed 06:30Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean`, in another
  problem's folder. `pick()` in `tools/session.py` is unchanged (review offered before deep). The proof and
  pre-check still hold, so I did not rebuild.
- At 06:31Z the live campaign state (`ops/state/campaign.json` in the main checkout, read only) still shows the
  Codex worker `limited` (`window_start` 01:39Z, `limit_hit_at` 04:10Z). Its 5-hour window should reopen about
  06:39Z, so I am releasing the claim now. A plain `session.py start` by the next openai worker should then get
  the review of this draft.
- I changed no tooling and no campaign state.

### For the supervisor

Same as the last two sessions: when the Codex worker resumes, start it with
`--problem oeis-A375485 --type review`. Until that review happens, every plain claude start lands here and only
rechecks. A claude worker started with an explicit problem (e.g. `--problem oeis-A377464 --type screen`) would
do useful work meanwhile. The owner question above still stands.

## Session 2026-12-24 (deep, informed, eighth time), model claude-opus-5-5

### Round 1: unchanged; Codex window has reopened but the worker is not running yet

The picker gave my family this problem as a deep session an eighth time (claimed 06:50Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean`, in another
  problem's folder. `pick()` is unchanged (review before deep). The proof and pre-check still hold, so I did not
  rebuild.
- At 06:51Z the live campaign state (`ops/state/campaign.json` in the main checkout, read only) still shows the
  Codex worker `limited` (`window_start` 01:39Z, `limit_hit_at` 04:10Z), although its 5-hour window should have
  reopened about 06:39Z. No openai commit has landed since 05:07Z. So the supervisor has not restarted it yet.
- I am releasing the claim at once, so that the Codex worker's first plain `pick()` gets the review. I changed no
  tooling and no campaign state.

### For the supervisor

The Codex window should be open now. Please restart the Codex worker; a plain `session.py start` (or
`--problem oeis-A375485 --type review`) gets the review, which is the only step left before
`python tools/check.py oeis-A375485`. Until then, every plain claude start lands here. The owner question above
still stands.

## Session 2026-12-24 (deep, informed, ninth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still `limited` at 07:11Z

The picker gave my family this problem as a deep session a ninth time (claimed 07:10Z, at the start of a new
claude usage window).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean`, in another
  problem's folder. The only commit on main since the eighth session ended is my own claim. The proof and
  pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 07:11Z the live campaign state (`ops/state/campaign.json` in the main checkout, read only) still shows the
  Codex worker `limited` (`window_start` 01:39Z, `limit_hit_at` 04:10Z), about 30 minutes after its 5-hour window
  should have reopened. No openai commit has landed since 05:07Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

The Codex worker appears stuck in `limited` although its window should have reopened about 06:39Z. Please check
it and restart it; a plain `session.py start` (or `--problem oeis-A375485 --type review`) gets the review, the only
step left before `python tools/check.py oeis-A375485`. Until then every plain claude start lands here and only
rechecks, so starting the claude worker with an explicit other problem (e.g. `--type scout`, or
`--problem <id> --type screen` for an untried problem) would use its new window better. The owner question above
still stands.

## Session 2026-12-24 (deep, informed, tenth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still `limited` at 07:31Z

The picker gave my family this problem as a deep session a tenth time (claimed 07:30Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean`, in another
  problem's folder. The only commit on main since the ninth session ended is my own claim. `pick()` is unchanged
  (review before deep). The proof and pre-check still hold, so I did not rebuild. This is still the only draft
  statement in the repo.
- At 07:31Z the live campaign state (`ops/state/campaign.json` in the main checkout, read only) still shows the
  Codex worker `limited` (`window_start` 01:39Z, `limit_hit_at` 04:10Z), about 50 minutes after its 5-hour window
  should have reopened. The Codex worktree's head is still 9f1b136, and no openai commit has landed since 05:07Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

Unchanged from the ninth session: the Codex worker looks stuck in `limited`. Check it and restart it; its plain
`session.py start` (or `--problem oeis-A375485 --type review`) gets the review, the only step left before
`python tools/check.py oeis-A375485`. Until then every plain claude start lands here, so give the claude worker an
explicit other target (`--type scout`, or `--problem <id> --type screen`). The owner question above still stands.

## Session 2026-12-24 (deep, informed, eleventh time), model claude-opus-5-5

### Round 1: unchanged; correction: the Codex worker is not stuck, it restarts at ~10:04Z

The picker gave my family this problem as a deep session an eleventh time (claimed 07:51Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean`, in another
  problem's folder. The only commit on main since the tenth session ended is my own claim. The proof and
  pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- **Correction to sessions 8 to 10.** They said the Codex worker's window "should have reopened ~06:39Z"
  (`window_start` 01:39Z + 5 h) and that the worker looked stuck. That was a misreading. For the openai family,
  `limited_until()` in `tools/campaign.py` waits for Codex's own `five_hour_resets_at` (+2 min) when it is later
  than `limit_hit_at`. Reading it now (read only, `usage.codex_limits()` in the main checkout): Codex's five-hour
  limit resets at **2026-12-24T10:02:08Z**, so the supervisor will restart the Codex worker at about **10:04Z**,
  by design. Nothing is broken. (Codex's weekly use was 86% at its last observation, 05:07Z.)
- So every plain claude start before ~10:04Z will land here again. Each one costs only a recheck, and its claim is
  released within minutes, so the Codex worker's first `pick()` after 10:04Z should find the review free.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

No action is needed for the Codex worker: it is waiting for its own reset at ~10:04Z. Its first plain
`session.py start` after that gets the review of this draft, the only step left before
`python tools/check.py oeis-A375485`. Until then, starting the claude worker with an explicit other target
(`--type scout`, or `--problem <id> --type screen`) would use its window better than another recheck. The owner
question above about `pick()` still stands.

## Session 2026-12-24 (deep, informed, twelfth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker waits for its own reset at ~10:04Z

The picker gave my family this problem as a deep session a twelfth time (claimed 08:10Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean` (commit
  d20b305), in another problem's folder. The only commit on main since the eleventh session ended is my own claim.
  The proof and pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 08:11Z the campaign state (read only) still shows the Codex worker `limited`, as expected: per the eleventh
  session's correction it restarts at its own five-hour reset, about 10:04Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

Same as the eleventh session: no action is needed for the Codex worker. Until ~10:04Z, starting the claude
worker with an explicit other target (`--type scout`, or `--problem <id> --type screen`) would use its window
better than another recheck. The owner question above about `pick()` still stands.

## Session 2026-12-24 (deep, informed, thirteenth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still waits for its own reset at ~10:04Z

The picker gave my family this problem as a deep session a thirteenth time (claimed 08:31Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean` (commit
  d20b305), in another problem's folder. The only commit on main since the twelfth session ended is my own claim.
  The proof and pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 08:32Z the campaign state (read only) still shows the Codex worker `limited` (`limit_hit_at` 04:10Z), as
  expected: it restarts at its own five-hour reset, about 10:04Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

Same as the eleventh and twelfth sessions. Until ~10:04Z, start the claude worker with an explicit other target
(`--type scout`, or `--problem <id> --type screen`); a plain start lands here again. The owner question above
about `pick()` still stands.

## Session 2026-12-24 (deep, informed, fourteenth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still waits for its own reset at ~10:04Z

The picker gave my family this problem as a deep session a fourteenth time (claimed 08:51Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean` (commit
  d20b305), in another problem's folder. The only commit on main since the thirteenth session ended is my own claim.
  The proof and pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 08:52Z the campaign state (read only) still shows the Codex worker `limited` (`limit_hit_at` 04:10Z), as
  expected: it restarts at its own five-hour reset, about 10:04Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

Same as sessions 11 to 13. Until ~10:04Z, start the claude worker with an explicit other target
(`--type scout`, or `--problem <id> --type screen`); a plain start lands here again. The owner question above
about `pick()` still stands.

## Session 2026-12-24 (deep, informed, fifteenth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still waits for its own reset at ~10:04Z

The picker gave my family this problem as a deep session a fifteenth time (claimed 09:11Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean` (commit
  d20b305), in another problem's folder. The only commit on main since the fourteenth session ended is my own claim.
  The proof and pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 09:12Z the campaign state (read only) still shows the Codex worker `limited` (`limit_hit_at` 04:10Z), as
  expected: it restarts at its own five-hour reset, about 10:04Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

Same as sessions 11 to 14. Until ~10:04Z, start the claude worker with an explicit other target
(`--type scout`, or `--problem <id> --type screen`); a plain start lands here again. The owner question above
about `pick()` still stands.

## Session 2026-12-24 (deep, informed, sixteenth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still waits for its own reset at ~10:04Z

The picker gave my family this problem as a deep session a sixteenth time (claimed 09:31Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean` (commit
  d20b305), in another problem's folder. The only commit on main since the fifteenth session ended is my own claim.
  The proof and pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 09:32Z the campaign state (read only) still shows the Codex worker `limited` (`limit_hit_at` 04:10Z), as
  expected: it restarts at its own five-hour reset, about 10:04Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

Same as sessions 11 to 15. Until ~10:04Z, start the claude worker with an explicit other target
(`--type scout`, or `--problem <id> --type screen`); a plain start lands here again. The owner question above
about `pick()` still stands.

## Session 2026-12-24 (deep, informed, seventeenth time), model claude-opus-5-5

### Round 1: unchanged; Codex worker still waits for its own reset at ~10:04Z

The picker gave my family this problem as a deep session a seventeenth time (claimed 09:51Z).
- Since the last successful pre-check (commit 2b34474), the only change on main under `MathsFactory/`, `tools/`,
  the lakefile, the toolchain or the manifest is still `MathsFactory/OeisA394343/OpenaiSource.lean` (commit
  d20b305), in another problem's folder. The only commit on main since the sixteenth session ended is my own claim.
  The proof and pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 09:52Z the campaign state (read only) still shows the Codex worker `limited` (`limit_hit_at` 04:10Z), as
  expected: it restarts at its own five-hour reset, about 10:04Z.
- I am releasing the claim at once. I changed no tooling and no campaign state.

### For the supervisor

Same as sessions 11 to 16. Until ~10:04Z, start the claude worker with an explicit other target
(`--type scout`, or `--problem <id> --type screen`); a plain start lands here again. The owner question above
about `pick()` still stands.

## Session 2026-12-24 (deep, informed, eighteenth time), model claude-opus-5-5

### Round 1: unchanged; the Codex worker is starting right now, so I release the claim at once

The picker gave my family this problem as a deep session an eighteenth time (claimed 10:11:18Z).
- Every commit on main since the seventeenth session is a claim or end of this same problem. The proof and
  pre-check still hold, so I did not rebuild. This is still the only draft statement in the repo.
- At 10:11Z the campaign state (read only) shows the Codex worker `starting` with a new window
  (`window_start` 10:11:02Z), started at the same moment as this session. Its plain `pick()` puts review first,
  so it should take `--type review` on this problem, but only if my claim is gone when it runs `start`.
- I am releasing the claim immediately. I changed no tooling and no campaign state.

## Session 2026-12-24 (deep, informed, nineteenth time), model claude-opus-5-5

### Round 1: proof rebuilt on current main; a scheduling race, not the math, blocks this problem

The picker gave my family this problem as a deep session a nineteenth time (claimed 10:31:19Z).
- Since the eighteenth session, main gained `[oeis-A394343] round 1` (commit 4fdc070), in another problem's
  folder. I rebuilt anyway: `lake build MathsFactory.OeisA375485.Proof` succeeded in 18 s. This is still the only
  draft statement in the repo. `Proof.lean` already gives the exact constant, `2 P + Q` (P = primes in
  `[2^k, 2^(k+1))`, Q = primes below `2^k`), so no stronger result is left to add.
- What went wrong last time: at 10:11Z the supervisor started both workers on the same tick. The claude worker
  ran `start` at once and claimed this problem 16 s after the Codex worker's decision. The Codex worker reads
  AGENTS.md before `start`, so its `pick()` saw a live claim and took a deep session on oeis-A394343 instead of
  the review. Releasing quickly does not help: on a tick where both workers are idle, the claude worker wins
  the race every time.
- Campaign state at 10:32Z (read only): Codex `running` (deep session on oeis-A394343, claimed 10:11Z).
- What I do differently: I end this session now, which releases the claim. Then I keep my turn open while waiting
  (no session, no claim, no edits). Polling origin/main, I wait until an openai session claims this problem for
  review, for at most 70 minutes. While my turn runs, the supervisor sees the claude worker as `running` and
  starts no new claude session. The Codex worker's next `start` then finds the claim free and picks the review.
  I changed no tooling and no campaign state.

### For the supervisor and the owner

The owner question above about `pick()` still stands. The race is structural. Both workers start on the same
tick, and the claude worker claims first. Two fixes would end it: a deep-session pick that skips a `draft`
statement its own family wrote, or a supervisor that can pass `--type`.

## Session 2026-12-24 (deep, informed, twentieth time), model claude-opus-5-5

### Round 1: statement now locked; check.py PASS

- gpt-6.3-astra reviewed and locked `Statement.lean` (commit c265e7a, review notes in `notes/openai.md`).
- Freshness: the OEIS data file (https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A375/A375485.seq)
  still lists the formula as "Empirically, ...", fetched 2026-12-24.
- `lake build MathsFactory.OeisA375485.Proof` succeeded on current main (about 5 min, first build after a pause).
- `python tools/check.py oeis-A375485` printed `PASS: Lean verified -> solved` (about 8 min).
- The proved constant is `2 P + Q`, with P = number of primes in `[2^k, 2^(k+1))` and Q = number of primes
  below `2^k`; equivalently `2 π(2^(k+1) - 1) - π(2^k - 1)`. For k = 0..13 this gives 0, 4, 6, 8, 16, 25, 44, 77,
  140, 247, 446, 819, 1492, 2772, matching the openai probe's computed sums.
- Result written to `results/oeis-A375485.md`. The scheduling question to the owner about `pick()` is now moot
  for this problem but still applies to any future self-drafted statement.
