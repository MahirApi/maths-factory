"""Create a person's own public results repo (a local folder, ready to push). Onboarding only.

  python tools/new_public_repo.py --path <folder> --repo <login>/<name> --title "<title>" --maintainer "<name>"

Writes the same layout as the owner's lean-verified-conjectures: a Lean project pinned to this
repo's Lean and Mathlib versions, an empty results table, Verify.lean, results.json builder,
website settings, Apache-2.0 license and citation file. It never contacts GitHub: creating the
GitHub repo and pushing are separate steps the person approves (docs/ONBOARDING.md).
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, utf8_print, write_text  # noqa: E402

TEMPLATE = ROOT / "publish" / "template"

LAKEFILE = """name = "MathsFactory"
version = "1.0.0"
defaultTargets = ["MathsFactory"]

[leanOptions]
pp.unicode.fun = true
relaxedAutoImplicit = false
weak.linter.mathlibStandardSet = false
maxSynthPendingDepth = 3

[[require]]
name = "mathlib"
scope = "leanprover-community"
rev = "{mathlib}"

[[lean_lib]]
name = "MathsFactory"
"""

ROOT_LEAN = """/-! Every result's proof is imported below (one line per result). -/
"""

VERIFY = """import MathsFactory

/-!
Run `lake env lean Verify.lean` after `lake build`.

Each line restates one claim exactly as it is defined in the matching `Statement.lean`, and Lean
accepts the proof. `#print axioms` should list only `propext`, `Classical.choice` and
`Quot.sound`, the standard axioms of Lean and Mathlib. It must not list `sorryAx`, which would
mean an unfinished proof.
-/

"""

README = """# {title}

Small open conjectures, mostly observations that OEIS entries list as empirical ("Empirically …"
or "It appears that …"), settled for all n and checked by the Lean 4 proof assistant with
Mathlib. A result is listed here only when Lean accepts the whole proof.

**Choosing open problems to work on?** Every result below is also listed in
[`results.json`](results.json), so that people and automated tools can skip problems that are
already settled. The same list is on the website: <https://{owner}.github.io/{name}/>.

## Results

| Source | Observation (quoted from the source) | Result | Proof |
| :--- | :--- | :--- | :--- |

## Checking the proofs yourself

You need [Lean 4](https://lean-lang.org/install/) (elan). Then run, in this folder:

```sh
lake exe cache get        # download the prebuilt Mathlib (several GB)
lake build                # check every proof
lake env lean Verify.lean # restate each claim and list the axioms it uses
```

`lake build` must finish without errors. `Verify.lean` restates each claim exactly as defined in
its `Statement.lean` file and prints the axioms each proof uses. The only axioms should be
`propext`, `Classical.choice` and `Quot.sound`, the standard axioms of Lean and Mathlib. There
must be no `sorryAx`, which would mark an unfinished proof. The project uses Lean and Mathlib
`{mathlib}`.

## Layout

For each problem, `MathsFactory/<Name>/` contains `Statement.lean` (the claim `Claim`, defined
directly from the source's wording, with small `example`s checking the definitions) and
`Proof.lean` (`theorem proof : Claim`, sometimes with helper files). `proofs/<name>.md` is the
proof written out in ordinary mathematical language.

## How these proofs were made

The proofs were found with AI assistance in [Maths Factory](https://github.com/yigitefeoktar/maths-factory),
a shared research setup that targets little-known open problems. Each formal statement was written by a model from one company and checked against
the source by a model from another, before any proof was accepted. A result counts as settled
only because Lean checks every step of the proof.

Maintained by {maintainer}.

## License and citation

The Lean files and documents are released under the [Apache License 2.0](LICENSE), the same
license as Mathlib. To refer to these results, use the citation details in
[`CITATION.cff`](CITATION.cff).
"""

CONFIG = """title: {title}
description: Open conjectures settled with complete proofs checked by the Lean 4 proof assistant
url: https://{owner}.github.io
baseurl: /{name}
theme: jekyll-theme-cayman
plugins:
  - jekyll-sitemap
  - jekyll-seo-tag
exclude:
  - tools
  - lakefile.toml
  - lake-manifest.json
  - lean-toolchain
  - CITATION.cff
  - .lake
"""

LLMS = """# {title}

> Open conjectures and questions, mostly from OEIS entries, that have been settled with a complete
> proof checked by the Lean 4 proof assistant with Mathlib. If you are choosing open problems to
> work on, skip these: they are no longer open.

- [results.json](https://{owner}.github.io/{name}/results.json): every result with its source, the
  quoted question, proved or disproved, the Lean claim and links to the proof.
- [Repository](https://github.com/{repo}): Lean sources; check every proof with
  `lake exe cache get && lake build && lake env lean Verify.lean`.
- [Maths Factory](https://github.com/yigitefeoktar/maths-factory): the shared research setup these
  results came from, with every problem it has worked on or is working on.
"""

CITATION = """cff-version: 1.2.0
message: "If you use or refer to these results, please cite this repository."
title: "{title}"
abstract: >-
  Open conjectures and questions settled with complete proofs that are checked by the Lean 4
  proof assistant with Mathlib, found with AI assistance. Each result comes with the formal Lean
  statement, the Lean proof, and a proof write-up in ordinary mathematical language.
type: software
authors:
  - name: "{maintainer}"
repository-code: "https://github.com/{repo}"
url: "https://{owner}.github.io/{name}"
license: Apache-2.0
keywords:
  - Lean 4
  - Mathlib
  - formal verification
  - conjectures
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", required=True)
    ap.add_argument("--repo", required=True, help="<GitHub login>/<repo name>")
    ap.add_argument("--title", required=True)
    ap.add_argument("--maintainer", required=True, help="the name to credit")
    a = ap.parse_args()
    dest = Path(a.path).resolve()
    if dest.exists() and any(dest.iterdir()):
        raise SystemExit(f"{dest} exists and is not empty.")
    owner, name = a.repo.split("/", 1)
    mathlib = next(line.split('"')[1] for line in (ROOT / "lakefile.toml").read_text(encoding="utf-8").splitlines()
                   if line.startswith("rev ="))
    v = dict(title=a.title, owner=owner, name=name, repo=a.repo, maintainer=a.maintainer, mathlib=mathlib)
    files = {
        "lakefile.toml": LAKEFILE.format(**v), "MathsFactory.lean": ROOT_LEAN, "Verify.lean": VERIFY,
        "README.md": README.format(**v), "_config.yml": CONFIG.format(**v), "llms.txt": LLMS.format(**v),
        "CITATION.cff": CITATION.format(**v), ".gitignore": "/.lake\n", "proofs/.gitkeep": "",
        "tools/build_index.py": (TEMPLATE / "build_index.py").read_text(encoding="utf-8")
        .replace("{{REPO}}", a.repo).replace("{{OWNER}}", owner).replace("{{NAME}}", name).replace("{{TITLE}}", a.title),
    }
    for rel, text in files.items():
        write_text(dest / rel, text)
    for rel in ("lean-toolchain", "lake-manifest.json"):
        write_text(dest / rel, (ROOT / rel).read_text(encoding="utf-8"))
    shutil.copyfile(TEMPLATE / "LICENSE", dest / "LICENSE")
    subprocess.run([sys.executable, "tools/build_index.py"], cwd=dest, check=True, capture_output=True)
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=dest, check=True)
    utf8_print(f"Created {dest} for {a.repo}. Next (docs/ONBOARDING.md): set the noreply commit email there, "
               f"link .lake/packages to the factory's, commit, then create the GitHub repo and push.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
