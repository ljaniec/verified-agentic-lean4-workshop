# Contributing

Start with the [six browser tasks](course/browser/README.md). The workshop
opens with about 15 minutes of Lean 4, then participants work through the
independent exercises at their own pace. Keep instructions in English.

## Make a change

- Work on a focused branch. Preserve the shared models in
  `VerifiedAgenticWorkshop/Scenarios/` and the claims in
  `scripts/browser_workshop.py`. Never weaken a claim to make a proof pass.
- For an exercise attempt, use the [local playground](playground/README.md).
  Keep personal attempts and diagnostics out of commits.
- For maintenance, edit the source and run
  `python3 scripts/browser_workshop.py generate` when the exports need updating.
  Review the diff in both `course/browser/starters/` and
  `course/browser/checkpoints/`. Keep answers out of the unfinished starters.
- For teaching materials, see the [presentation guide](presentation/README.md).
  Check relative links and inspect any changed PDF pages at reading size.

## Check locally

Use Bash 4 or newer, `awk`, Python 3.11–3.13, `uv`, and the Lean toolchain in
[lean-toolchain](lean-toolchain). Both the library and browser files use
Lean's standard library. Run these commands from the repository root.

```bash
uv sync --locked
./workshop check
```

The full check runs the browser exercises, scans for proof bypasses, builds the
Lean library, and runs Ruff, mypy, and pytest. For a quicker iteration, use
`./workshop browser check` to check the exports or `./workshop check --lean-only`
to include the library build without the Python development tools.

A successful rehearsal accepts all six completed proofs and the Task 00 starter.
It also confirms that starters 01–04 leave goals open and that Task 05's first
proof fails. Preserve these teaching examples.

Open a pull request describing what changes for participants and which checks
you ran. GitHub Actions are intentionally disabled. Keep validation local.
