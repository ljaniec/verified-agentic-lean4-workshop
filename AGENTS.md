# Agent instructions for the Lean 4 workshop

The [participant guide](course/browser/README.md) covers six independent
browser tasks after about 15 minutes of Lean 4 introduction. Follow the
group's pace. The [presentation guide](presentation/README.md) links the
slides, agenda, and printable notes.

## Helping a participant

1. Read the guide and the entire starter for the selected task.
2. Work only in the participant's copy. For Tasks 01–05, edit only the final
   proof after `:= by`. Keep the definitions and theorem statement fixed.
   Task 00 starts complete. Temporarily change the right side to `n + 1` to
   observe rejection, then restore `n`.
3. In Lean Web, wait for checking to finish and inspect **All Messages**.
   Locally, use `playground/current/Current.lean`. After each edit, run
   `./workshop browser check --task 01 playground/current/Current.lean` with
   the selected task number. For the temporary Task 00 change, omit
   `--task 00` so Lean can demonstrate the error. Restore the claim and
   check again with `--task 00`.
4. Stop when the exact file passes without errors, warnings, or bypasses.
   Report what Lean checked and any limitations.

The unfinished starters are deliberate. Never edit shared models, regenerate
exports, or change a starter in place to complete an exercise. Open
`course/browser/checkpoints/` only when the participant requests an answer
or during the scheduled walkthrough.

## Proof integrity

AI output is never a certificate. Only report acceptance after the exact file
compiles with the selected toolchain. A generic file check without `--task`
does not compare the file with a workshop claim.

Never weaken the specification or modify the static guard to permit a candidate.
Never use `sorry`, `admit`, new axioms or constants as proof assumptions,
`Lean.sorryAx`, `native_decide`, `implemented_by`, or any other proof bypass.
A theorem about the model only establishes its stated property under its
assumptions. It cannot certify the entire physical system.

## Maintaining the repository

Explicit requests to audit, organize, or update the workshop are maintenance.
Follow [CONTRIBUTING.md](CONTRIBUTING.md), stay within the requested scope,
and preserve the specifications and ignored participant work. Use a `codex/`
branch and the requested pull request workflow.

Run `./workshop browser check` and the relevant local checks after meaningful
changes. `./workshop check` includes the pinned Lean build, browser checkpoints,
Python checks, and scanner regression tests. `./workshop task check` is an alias
for the browser bundle check.

Keep all repository material in English. GitHub Actions are intentionally
disabled. Never commit credentials, model weights, participant data, caches,
or runtime artifacts. The workshop requires no cloud account or model setup.
