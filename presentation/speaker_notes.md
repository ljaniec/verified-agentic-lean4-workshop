# From Hallucination to Proof | Speaker notes

**Materials by Łukasz Janiec · Originally presented by Mariusz Pawlus**

Allow about **15 minutes for the Lean 4 introduction** on slides 1-9. Then work
through the six tasks at the group's pace. Each task has a fresh starter, so
everyone can rejoin the group at any point.

## Slide 1 · From Hallucination to Proof

“An AI assistant suggests a change to the software that controls a robot.
What would persuade you to accept it? Today we'll ask Lean to check a precise
claim about that change.”

**Ask the group** what evidence they already use in code review. Keep one
example in mind for the closing discussion.

## Slide 2 · Why this matters

“Suppose the operator cancels a mission while a route is still available.
A refactor changes the order of two checks. Suddenly the robot chooses to
drive. Both branches look reasonable when you read them in isolation.”

**Ask** which condition should take priority. Save the answer for Task 02.

## Slide 3 · Tests and theorems

“A test can expose a bad transition. A proof can show that every transition
starting from a safe state ends in a safe state, within our model.”

**Point out the premise** `h : Safe s` and the conclusion `Safe (step s e)`.
Ask what the theorem promises if the starting state is already unsafe.
The premise fails, so this theorem gives no guarantee for that input.

## Slide 4 · How Lean checks a proof

“Lean is a programming language and a proof assistant. A proposition is a
type. A proof is a term of that type. Tactics help us construct the term,
and Lean's kernel checks it.”

**Read one example aloud.** In `example (n : Nat) : n + 0 = n := by`, the
variable ranges over natural numbers. The claim follows the second colon.
The proof starts after `by`. Lean can reduce `n + 0` to `n`, so `rfl` works.

## Slide 5 · System, model and requirement

“A state field records whether an actuator is enabled. How would we know
that field matches the hardware? Even if it does, have we asked for the right
property?”

**Ask** what else must change when a node becomes inactive.

<!-- pagebreak -->

# Introducing the examples | Slides 6-10

## Slide 6 · Lifecycle resources

“The application tracks the lifecycle mode, an open sensor, a log file and
an actuator. Deactivation changes the mode to inactive. Which of those
resources could still be in use?”

**Trace the faulty transition.** Start with all three flags true. The mode
changes and the flags stay true. A test of the mode alone would pass.
Our invariant requires active mode for any open handle or enabled actuator.
Active mode also requires both handles to be open.

## Slide 7 · Refactoring a decision

“Here is the cancellation example again. The behavior tree tries its branches
in order. The first matching condition determines the action. The buggy
finite-state machine checks for a path too early.”

**Invite a prediction.** Set cancellation and path availability to true and
goal reached to false. The tree stops and cancels. The buggy policy drives.
Our comparison concerns the action chosen on a single tick.

## Slide 8 · Checking an AI suggestion

“An assistant can propose a proof. We can also write it ourselves. Whichever
we choose, keep the same model and requirement, run Lean and read what it says.”

**Show the feedback loop.** In Lean Web, wait for checking to finish and open
**All Messages**. An error can help us repair the proof. A failed attempt alone
does not establish that the claim is false.

## Slide 9 · Where the evidence ends

“Which parts of a robot have we left out? Our model has no network delays,
hardware faults or concurrent behavior tree nodes. The trace monitor checks
a small teaching policy. In the planning example we supply an uncertainty
interval, and the sensor still needs its own validation.”

Ask for one assumption the group would investigate before deployment.

## Slide 10 · Open Lean Web and start Task 00

**Switch to the browser.** Open `https://live.lean-lang.org/` and show
Task 00 in the repository README. Select **Raw** on GitHub and copy the
entire file. Replace all the text in the editor. Keep **All Messages** visible.

“Each starter includes the definitions it needs. Save your work before you
replace it with the next file. For Tasks 01-05, change only the final proof
after `:= by`.”

<!-- pagebreak -->

# Hands-on proofs | Slides 11-13

## Slide 11 · Task 00 · Check a proof

**Demonstrate acceptance.** Wait for the whole file to pass. Point to
`n + 0 = n` and the proof `rfl`. Both sides reduce to the same term.

**Demonstrate rejection.** For this experiment only, change the right side
to `n + 1`. Read Lean's diagnostic. Ask for a counterexample to the new claim.
At `n = 0` it says `0 = 1`. Restore the original statement and check it again.

“In the next tasks, the definitions and the statement stay fixed. Replace
the unfinished proof and check the whole file for errors and warnings.
Don't leave a proof hole or add an assumption to make a goal disappear.”

## Slide 12 · Task 01 · Preserve the resource invariant

**Compare the transitions.** In the faulty version, deactivation leaves the
sensor and log open and the actuator enabled when starting from `activeState`.
The repair sets all three flags to false. The Lean starter already contains
the corrected `step`. Ask the group to prove that it preserves `Safe`.

“Four modes, eight flag combinations and six events give 192 possible pairs
of states and events. Each of the three nonactive modes allows only one safe
flag combination. Active mode allows two, since the actuator can be on or off.
That gives five safe states and 30 pairs that meet the premise.”

```lean
rcases s with ⟨m, sensor, log, act⟩
cases m <;> cases sensor <;> cases log <;> cases act <;> cases e <;>
  simp [Safe, step, initial, activeState] at h ⊢
```

**Ask** why the proof uses the hypothesis `h`. Some events leave the state
unchanged, so safety can depend on the input already being safe.

## Slide 13 · Task 02 · Compare the two policies

“Cancellation comes first, then success, then driving if a path is available.
If none applies, request a plan. Can we prove the corrected policy agrees
with the tree on every observation?”

**Show the eight possibilities.** Unpack the observation into three Booleans.
Pause before the final `<;> rfl` to show the eight distinct goals.

```lean
rcases obs with ⟨cancel, goal, path⟩
cases cancel <;> cases goal <;> cases path <;> rfl
```

**A shorter proof also works.** In this model, unfolding both definitions
gives the same decision logic. Lean can check the equality with `rfl` alone.

<!-- pagebreak -->

# Traces, uncertainty and repair | Slides 14-16

## Slide 14 · Task 03 · Detect a stale update

“Imagine receiving two order messages. Both carry order ID 7 and update ID 0.
What can you tell from the second message in isolation?”

**Trace the monitor.** The first message starts order 7 at update 0.
For another update to this order, our monitor requires a strictly larger ID.
The second message repeats 0. Ask the group to predict which error the
monitor returns before they try the proof.

Replace the final `skip` with `decide`. Lean checks the computation and proves
that the result is `.error .orderUpdateNotIncreasing`. The theorem establishes
the exact diagnostic for this pair of messages. Full VDA 5050 conformance
would require many more rules.

## Slide 15 · Task 04 · Compare a point and an interval

**Start with the number line.** The path covers `[0, 8]`. An obstacle estimate
of 10 falls outside the path. Ask what the planner should do if the obstacle
might be anywhere in `[6, 10]`.

“The overlap runs from 6 to 8. The point estimate leads to acceptance. The
interval leads to fallback. The theorem asks us to prove both decisions
together.”

Use `decide` for the concrete example. Ask what evidence would justify the
interval itself. The proof says nothing about how often the sensor places
the real obstacle inside the interval.

## Slide 16 · Task 05 · Repair a rejected proposal

**Show the rejection first.** Paste the entire starter. Read the actual
diagnostic for `rfl`. Lean expects a relation such as equality for this tactic.
Here the goal is the safety property `Safe (step activeState .deactivate)`.

“Which tactic did we just use to check a concrete, decidable claim? Try it
here, keeping the statement exactly as it is.”

```lean
theorem deactivation_from_active_is_safe :
    Safe (step activeState .deactivate) := by
  decide
```

**Check the repair.** Replace only `rfl` with `decide` and let Lean finish.
Look for errors or warnings in **All Messages**. This proves safety for one
deactivation from the chosen active state. Ask how that differs from Task 01.

An assistant can suggest the same repair if given the starter and diagnostic.
The group can complete the exercise without an AI service.

<!-- pagebreak -->

# Closing discussion and backup plan | Slides 17-18

## Slide 17 · What did we establish?

“Which proofs covered a whole class of inputs? Which answered a question
about one concrete example?”

**Return to the opening question.** Task 01 covers every modeled event
from a safe state. Task 02 compares all eight observations. Tasks 03 and 04
establish results for a particular trace and particular planner inputs.
Task 05 checks a single transition.

“A reviewer still needs to ask whether the model matches the system, whether
the requirement captures the risk and whether the production code implements
the model. Which part would you check first on your own project?”

## Slide 18 · Questions and resources

“Thank you. The repository has all six tasks, hints and complete proofs.
You can repeat any exercise on its own. What would you like to try next?”

**Workshop materials**
`https://github.com/ljaniec/verified-agentic-lean4-workshop`

**Community links**
`https://machinekind.ai/links/`

## When the group needs a different pace

**If someone falls behind**, ask them to save their proof and open the next
starter. Each task stands alone.

**If time is short**, demonstrate Tasks 03 and 04. Ask the group to predict the
outcome before showing each proof. Leave space to discuss what remains unproved.

## If the connection fails

**Prepare in advance.** Keep the repository, slides and a working Lean toolchain
on the presenter laptop. Run the following from the repository root to check
the completed proofs and the expected starter failures.

```bash
./workshop browser check
```

**For a saved Task 05 attempt**, use the matching task number and the path to
the saved file. Project the diagnostic, repair the proof and run the check again.

```bash
./workshop browser check --task 05 playground/current/Current.lean
```
