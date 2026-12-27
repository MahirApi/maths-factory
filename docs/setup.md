# Setting up Maths Factory on a machine

New people: let your agent walk you through [ONBOARDING.md](ONBOARDING.md); it uses these steps.

1. Install Git, Python 3.11+, the GitHub CLI, and Claude Code and/or Codex.
2. Install Lean's version manager, elan:
   - Windows (PowerShell): download
     `https://raw.githubusercontent.com/leanprover/elan/master/elan-init.ps1` and run
     `& .\elan-init.ps1 -NoPrompt $true -DefaultToolchain none`
   - macOS/Linux: `curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -s -- -y --default-toolchain none`
3. Clone the repo, then in its folder run:
   ```
   lake exe cache get      # downloads prebuilt Mathlib (~5 GB, takes a while)
   python tools/check.py example-even-product
   ```
   The check should print `PASS`.
4. Optional, for importing problems: `python tools/sources.py` downloads formal-conjectures
   and the Erdős database into `.cache/`.

Known issue on Windows: right after installing elan, a Lean toolchain download can fail with
"could not rename temp toolchain directory ... Access denied" (antivirus scanning the files).
Run the same command again.
