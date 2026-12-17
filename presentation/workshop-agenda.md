# From Hallucination to Proof | Presenter cue sheet

**Materials by Łukasz Janiec · Originally presented by Mariusz Pawlus**

Open `https://github.com/ljaniec/verified-agentic-lean4-workshop` and
`https://live.lean-lang.org/`. Keep the slides and starter files handy.

## Slides 1-9 · Introduce Lean 4 in about 15 minutes

Ask what evidence would justify accepting an AI suggestion. Compare a test
with a theorem. Read the assumptions and goal aloud. Explain how tactics
build a proof and Lean's kernel checks it. Discuss what the model leaves out.

## Slides 10-11 · Task 00 · Check a proof

Copy the entire **Raw** starter into Lean Web. Check `n + 0 = n`. Temporarily
change the right side to `n + 1`. Read the error, try `n = 0`, then restore
the original claim and check again.

**Follow the group's pace.** For Tasks 01-05, replace the whole file each time,
edit only the final proof and wait for **All Messages** to show no errors or warnings.

## Slide 12 · Task 01 · Preserve the resource invariant

Faulty deactivation retains all three flags. The repaired step clears them.
Split the state and event into cases, then simplify with the safety hypothesis.
Of 192 state and event pairs, 30 start in a safe state.

## Slide 13 · Task 02 · Compare two decisions

Cancellation and a path are both present. The tree stops and the buggy policy
drives. Prove agreement for the corrected policy across all eight observations.
Three Boolean case splits make the cases visible. A direct `rfl` also works.

## Slide 14 · Task 03 · Detect the stale update

Repeat order 7, update 0. Use `decide` to prove the monitor returns
`.error .orderUpdateNotIncreasing` for this trace.

## Slide 15 · Task 04 · Compare the planner inputs

The estimate 10 lies outside `[0, 8]`. The interval `[6, 10]` overlaps the path.
Use `decide` to prove acceptance and fallback for these inputs.

## Slide 16 · Task 05 · Repair a rejected proposal

Read the `rfl` error, replace it with `decide` and check again. Ask how this
one deactivation differs from the general claim in Task 01.

## Slides 17-18 · Close with a question

Which assumption would you check on a real robot? Share the repository.
If the network fails, use the prepared local copy and `./workshop browser check`.
