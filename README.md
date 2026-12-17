# From Hallucination to Proof

**Trustworthy AI Agents with Lean 4**

**[Latest release](https://github.com/ljaniec/verified-agentic-lean4-workshop/releases/latest)** ·
[Workshop ZIP (v0.2.0)](https://github.com/ljaniec/verified-agentic-lean4-workshop/releases/download/v0.2.0/verified-agentic-lean4-workshop-v0.2.0.zip) ·
[Slides (PDF)](https://github.com/ljaniec/verified-agentic-lean4-workshop/releases/latest/download/workshop-slides.pdf) ·
[Agenda (PDF)](https://github.com/ljaniec/verified-agentic-lean4-workshop/releases/latest/download/workshop-agenda.pdf) ·
[Speaker notes (PDF)](https://github.com/ljaniec/verified-agentic-lean4-workshop/releases/latest/download/speaker_notes.pdf)

A robot switches to *inactive*, but its actuator stays enabled. A test that checks
only the mode passes. What would it take to show that **every** transition from
a safe state keeps the resources safe?

In this workshop you’ll use Lean 4 to check that claim, compare two robot
controllers and repair a failed proof. You can work on your own or with an AI
assistant. All six exercises run in a browser. No installation, account or API
key is required.

## Try it now

1. Open [Lean Web](https://live.lean-lang.org/) and [Task 00](course/browser/starters/00_VerificationGate.lean)
   in separate tabs. On GitHub, select **Raw** and copy the whole file.
2. Replace everything in the editor. Wait for checking to finish and open
   **All Messages**. The first example should have no errors or warnings.
3. Change the right side of `n + 0 = n` to `n + 1`. Read the error, then
   restore `n` and check again. A rejected proof tells you that this attempt
   failed. Here, substituting `n = 0` also shows why the changed claim is false.

**[Continue with the task guide](course/browser/README.md)** for instructions,
hints and solutions. Each file stands alone. Save your work before replacing it
with the next starter.

## Exercises

| Starter | What you check |
| --- | --- |
| [00 · Verification gate](course/browser/starters/00_VerificationGate.lean) | How Lean responds when a claim changes |
| [01 · Lifecycle resources](course/browser/starters/01_LifecycleResources.lean) | A repaired transition preserves the resource invariant from every safe state |
| [02 · Behavior Tree to finite state machine](course/browser/starters/02_BehaviorTreeRefinement.lean) | Both policies make the same decision for all eight observations |
| [03 · Temporal traces](course/browser/starters/03_TemporalTrace.lean) | A repeated order update triggers the expected diagnostic |
| [04 · Uncertainty](course/browser/starters/04_Uncertainty.lean) | A point estimate and an interval lead to different planning decisions |
| [05 · Proof repair](course/browser/starters/05_AgentRepair.lean) | Lean rejects the proposed proof of a safe deactivation, then accepts the repair |

For Tasks 01–05 change **only the final proof** after `:= by`. The `skip` in
Tasks 01–04 leaves a goal open. Task 05 starts with a deliberately incorrect
`rfl`. Keep the model and claim intact. A solution must pass the whole file
without errors, warnings, proof holes or added assumptions.

The proofs concern small [Lean models](VerifiedAgenticWorkshop/Scenarios/).
Tasks 03 and 04 check specific examples. Engineers still need to establish how
the models relate to real hardware, protocols and sensor data.

## Teach the workshop

Use the [slides](presentation/workshop-slides.pdf) for a short Lean introduction
and let the group work through the tasks at its own pace. The
[facilitator guide](docs/facilitator-guide.md) includes rehearsal and fallback
instructions. Print the [one-page agenda](presentation/workshop-agenda.pdf)
or the [full speaker notes](presentation/speaker_notes.pdf).

## Run locally

With Git, Bash, Python 3.11+ and [elan](https://github.com/leanprover/elan)
installed, run these commands from a terminal.

```bash
git clone https://github.com/ljaniec/verified-agentic-lean4-workshop.git
cd verified-agentic-lean4-workshop
elan toolchain install leanprover/lean4:v4.28.0
./workshop browser check
```

Look for `BROWSER_WORKSHOP_OK`. This checks the six completed files and the
expected behavior of all six starters. To check **your own proof**, follow the
[local exercise instructions](playground/README.md). See
[offline setup](docs/offline-mode.md), [troubleshooting](docs/troubleshooting.md)
or [contributing](CONTRIBUTING.md) for more detail.

## License and credits

The [MIT License](LICENSE) covers the original code and teaching materials,
including the exercises, slides, agenda and speaker notes. Keep the copyright
and license notice with copies or substantial portions you redistribute.

Workshop materials by Łukasz Janiec. Originally presented by Mariusz Pawlus.
