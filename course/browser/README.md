# Six Lean 4 exercises

Open [Lean Web](https://live.lean-lang.org/) in one tab and keep this guide in
another. Each exercise includes all the definitions it needs. You can start at
any task, with or without the [slides](../../presentation/workshop-slides.pdf).

## How to work through a task

1. Open a starter below. Select **Raw** on GitHub, copy the **whole file** and
   replace the editor contents. Save your previous attempt first.
2. Find the final `example` or `theorem`. Read the inputs and assumptions in
   parentheses, then the claim between `:` and `:= by`.
3. For Tasks 01–05, replace only the proof. Keep its indentation and leave the
   closing `end` line in place. Tasks 01–04 start with `skip`, which leaves an
   unsolved goal. Task 05 starts with a failing proof.
4. Wait for checking to finish. Inspect **All Messages** for the whole file.
   The goal view only describes the cursor position. Your solution should have
   no errors or warnings. Do not use `sorry`, `admit`, new assumptions,
   `native_decide` or other ways to bypass the proof.

If you get stuck, expand the solution under that task. For local checks we use
Lean 4.28.0. The browser may offer a different version. If you see an unexpected
error, try the [troubleshooting guide](../../docs/troubleshooting.md).

## Task 00 · See what Lean checks

[Open Task 00](starters/00_VerificationGate.lean)

This is the only starter that already passes. For a natural number `n`, Lean
reduces `n + 0` to `n`. The tactic `rfl` closes the goal because both sides
reduce to the same term.

Change the right side to `n + 1` and read the diagnostic. Can you give a value
of `n` that disproves the changed statement? Try zero. Restore the original
statement and check that the error disappears.

A failed proof attempt alone tells you nothing conclusive about the truth of
the statement. Task 05 will give you a true claim with a failing proof.

## Task 01 · Keep resources safe

[Open Task 01](starters/01_LifecycleResources.lean)

Read the `.active, .deactivate` branch in `buggyStep`. It changes the mode to
inactive while retaining the sensor, log and actuator flags. Which parts of
`Safe` does that violate when starting from `activeState`?

The corrected `step` clears the flags. Your goal is to prove that for **any**
state `s` and event `e`, the assumption `h : Safe s` implies `Safe (step s e)`.

**Hint.** Use `rcases` to unpack the state, then `cases` on its mode, three
flags and the event. Simplify the hypothesis and the goal together using
`simp [Safe, step, initial, activeState] at h ⊢`. The symbol `⊢` means the goal.

<details>
<summary>Show the solution and explain the case count</summary>

[Complete Task 01](checkpoints/01_LifecycleResources.lean)

Four modes and three Boolean flags give 32 states. The three non-active modes
require all flags to be false. Active mode requires both sensor and log, and
allows either actuator value. Only five states satisfy the premise. Of the 192
state/event pairs, 30 start in a safe state. In the other cases the hypothesis
contradicts the flag values, which closes the implication.

</details>

## Task 02 · Compare two control policies

[Open Task 02](starters/02_BehaviorTreeRefinement.lean)

The Behavior Tree (BT) handles cancellation first, then a reached goal, then an
available path. If none applies, it requests a plan. The buggy finite state
machine (FSM) gives the path priority. Try `cancelRequested = true`,
`goalReached = false` and `pathAvailable = true`. The BT stops and the buggy
FSM drives.

Compare the repaired `fsmDecision` with `btDecision`. The exercise calls them
`fsmStep` and `btStep`. Prove that their decisions agree for every observation.

**Hint.** Use `rcases` to unpack `obs` into three Boolean variables. Split each
one with `cases`. Use `<;>` to apply the next tactic to every resulting goal.
Inspect the eight goals before finishing them with `rfl`.

<details>
<summary>Show the solution and a shorter proof</summary>

[Complete Task 02](checkpoints/02_BehaviorTreeRefinement.lean)

Three Boolean inputs give eight observations. The case split makes them
explicit. Here `rfl` alone also works because Lean can unfold both definitions
to the same expression. The theorem covers one decision per observation.
Concurrent execution and controller timing are outside the model.

</details>

## Task 03 · Detect a stale update

[Open Task 03](starters/03_TemporalTrace.lean)

The trace sends order 7 with update 0 twice. Each message has the right shape.
The first establishes the current update, and the second fails the monitor's
strict increase rule. Prove that `runDetailed` returns exactly
`.error .orderUpdateNotIncreasing`.

**Hint.** For a concrete proposition that Lean can decide by computation, try
the tactic `decide`.

<details>
<summary>Show the solution</summary>

[Complete Task 03](checkpoints/03_TemporalTrace.lean)

This proves the diagnostic for this particular trace under a simplified policy
inspired by VDA 5050. Full protocol conformance would require a wider model.

</details>

## Task 04 · Compare a point estimate with an interval

[Open Task 04](starters/04_Uncertainty.lean)

The path covers the closed interval `[0, 8]`. An obstacle estimate of `10`
lies outside it. The possible obstacle positions `[6, 10]` overlap the path
from 6 through 8. Predict what each planner will do before checking.

**Hint.** The symbol `∧` joins two claims. Lean can decide the conjunction by
computing both concrete decisions.

<details>
<summary>Show the solution</summary>

[Complete Task 04](checkpoints/04_Uncertainty.lean)

The point-based planner returns `.accept`. The interval-based planner returns
`.fallback`. The example leaves open whether the supplied interval contains
the real obstacle.

</details>

## Task 05 · Repair a rejected proposal

[Open Task 05](starters/05_AgentRepair.lean)

1. Read the error at the final `rfl`. Lean expects a reflexive relation such
   as equality. The goal here is a property of a particular state.
2. Propose a repair yourself or give the complete starter and the exact
   diagnostic to an assistant. Keep the claim fixed.
3. Replace only the failed proof and check **All Messages** again.

An optional prompt for an assistant follows.

```text
Repair only the final proof after := by. Keep all definitions and the
theorem statement unchanged. Use the Lean diagnostic I provide. Do not add
assumptions, proof holes or unchecked computations. Explain the repair.
```

<details>
<summary>Show the repair</summary>

[Complete Task 05](checkpoints/05_AgentRepair.lean)

Replace the final `rfl` with `decide`. Lean can compute safety for this specific
deactivation. Compare the result with Task 01, which covers every safe input
state and every event.

</details>

## What did we establish?

Which claims covered all modeled inputs? Which checked a single example? Pick
one omitted detail, such as a sensor failure or delayed cancellation, and ask
what would have to change in the model to reason about it.

[Workshop overview](../../README.md) · [Local exercises](../../playground/README.md)
· [Facilitator guide](../../docs/facilitator-guide.md)
