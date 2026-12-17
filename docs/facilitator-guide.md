# Teaching the workshop

Use the [slides](../presentation/workshop-slides.pdf) alongside the
[one-page agenda](../presentation/workshop-agenda.pdf) or
[full speaker notes](../presentation/speaker_notes.pdf). Share the
[task guide](../course/browser/README.md) with participants. Before the
session, run through the [rehearsal checklist](facilitator-rehearsal.md).

## Introduce Lean 4

Allow about 15 minutes for slides 1–9. On slide 2, ask what the robot should
do when a cancellation arrives while a route is available. On slide 3, switch
to deactivation. What would a test of the mode alone miss if the actuator
stayed enabled? Read the preservation theorem aloud, including the assumption
that the initial state is safe.

Explain what a theorem statement asks for, how tactics construct a proof and
what Lean checks. A human or an assistant can suggest a proof. Everyone checks
the same claim. Leave editor setup for slide 10.

## Work through the tasks

Open [Lean Web](https://live.lean-lang.org/) and demonstrate how to copy a
whole starter from GitHub using **Raw**. Keep **All Messages** visible. Ask
participants to predict the result before you show the corresponding solution.

| Slides | Question to ask | What to look for |
| --- | --- | --- |
| 10–11 | What happens when we change the right side to `n + 1`? | Lean rejects `rfl`. Restore the original statement. |
| 12 | Which resources stay open after the faulty deactivation? | The corrected transition preserves `Safe` given a safe input. |
| 13 | What if cancellation and a path arrive together? | The buggy controller drives. The repaired policy agrees with the tree on all eight observations. |
| 14 | Can two well-formed messages make a bad trace? | The second update for order 7 repeats update 0. |
| 15 | Where do the two intervals overlap? | Positions 6 through 8 explain the fallback. |
| 16 | Does an error mean the claim is false? | For this goal, replacing `rfl` with `decide` proves the same claim. |

Let the group set the pace. Save unfinished proofs before changing files.
If time is short, project the [completed examples](../course/browser/checkpoints/)
for Tasks 03 and 04. If an assistant is unavailable, have someone suggest the
repair for Task 05. For a network outage, use the [offline demonstration](offline-mode.md).

## Close with the limits of the proofs

On slides 17–18, ask the group to distinguish universal claims from concrete
examples. What would it take to show that a real sensor's uncertainty interval
contains the obstacle? The formal proof checks the planner's decisions for
the supplied inputs. Collecting evidence for the inputs is a separate task.
