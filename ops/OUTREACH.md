# Telling people about results

For control threads. Publishing a result in the person's own public repo
([PUBLISHING.md](PUBLISHING.md)) is the main channel, and for most results it is the only step
needed: the repo's `results.json`, website and `llms.txt` are how people and automated tools find
out a problem is settled. Everything below is optional, outward-facing, and done only with the
person's clear yes each time.

**Never post, submit, comment or open issues anywhere in a person's name without their yes.**
Where a venue wants a person's own words (the OEIS, forums), draft facts for them if they ask,
and they write and send it.

## Where things stand (owner, 2026-12-27)

| Channel | Done so far | What others should do |
| :--- | :--- | :--- |
| Own public repo + website + `results.json` | Owner: lean-verified-conjectures, 56 results | Every person: yes, through PUBLISHING.md |
| Zenodo DOI | Owner: concept DOI 10.5281/zenodo.25685013 | Optional, once per repo (below) |
| Epoch's OEIS Open tracker | Owner: one heads-up issue for all 56 (epoch-research/LeanOpenProblems#88) | Only for results on their list (below) |
| Lean Zulip | Owner: one post in "AI authored projects" about the factory and its results | At most one post per person, about their own repo, in their own words |
| Lean Pool | Declined 2026-12-27: independent small proofs with no shared library are not the "medium-to-large project" it wants | Don't propose again |
| OEIS entries | Parked by the owner (they will come back to it) | Never submit for anyone (below) |
| formal-conjectures (Google DeepMind) | Parked | No pull requests there without the owner |

## The OEIS

The OEIS's policy [Use of AI for OEIS Submissions](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions)
(5 December 2026) applies to every OEIS edit about our results:

- A human submits and is responsible for correctness, and must understand what they submit. An
  AI can't be an author.
- A proved conjecture gets a minimal edit: the original "Empirically..." / "It appears that..."
  line stays, `[Proved in <Author> (2026). - ~~~~]` is added to it, plus one Links line to the
  proof document. The proof must be formally verified (Lean qualifies).
- Text in the comment boxes and replies to editors must be the person's own words, not AI text.
- Serial or bulk submissions need the editors' permission first.
- If an AI-assisted contribution turns out wrong, all of that person's contributions can be
  reverted.

So: never edit or submit an OEIS entry for anyone, and never write their comment-box text. If a
person wants to submit, help them understand the proof (plain-language walk-through of their
`proofs/<id>.md`), prepare the exact edit lines, and check facts in what they write. Before they
edit an entry, check its history page (`oeis.org/history?seq=A......`) for a pending edit, and
tell the owner which entry, so two people never edit the same one. The owner's own plan, as an
example of the format: [publish/OEIS-SUBMISSION.md](../publish/OEIS-SUBMISSION.md).

## Zenodo DOI (optional, once per repo)

A DOI gives the person's results a permanent citable address.

1. The person signs in at zenodo.org with GitHub (they do this themselves) and, under
   GitHub → Repositories, turns on their results repo.
2. With their yes, create a GitHub release in that repo (`gh release create v1.0.0 --title ...
   --notes ...`). Zenodo archives it and makes a DOI within minutes.
3. Add the concept DOI (the one that always points to the newest version) to the repo: a badge
   in `README.md`, `doi:` in `CITATION.cff`, and `"doi"` in `tools/build_index.py` (it is
   `None` in a new repo), then run `python tools/build_index.py` so `results.json` carries it.

Every later release becomes a new version under the same concept DOI. Cut one after a batch of
new results, not after every result, and only with the person's yes.

## Epoch's OEIS Open

Epoch AI tracks OEIS conjectures that AI systems attempt
(`raw.githubusercontent.com/epoch-research/LeanOpenProblems-results/HEAD/metadata/oeis/conjectures.json`,
492 items on 2026-12-27). If a new result settles one of **those** items, the person may report it
as an issue on `epoch-research/LeanOpenProblems` (precedent: #86). Results not on their list are
already covered by the owner's heads-up (#88): don't open one issue per result. A later batch
update there is the owner's call.

## Replies and corrections

Someone may open an issue on a person's results repo, or reply elsewhere, saying a statement or
proof is wrong. Treat it as a possible error: re-check the statement against the source and re-run
`tools/check.py`. If the result is wrong, remove it at once (PUBLISHING.md, last paragraph) and tell
the person and the owner. If it is right, help the person answer in their own words.
