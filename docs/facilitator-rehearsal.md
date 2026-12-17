# Rehearsal checklist

Use the laptop and connection you plan to use for the workshop.

## In the browser

1. Open the [task guide](../course/browser/README.md) and
   [Lean Web](https://live.lean-lang.org/). Note the editor's Lean version.
2. Copy the full Task 00 starter from GitHub's **Raw** view. Wait for checking
   to finish, inspect **All Messages**, then try the edit and restore it.
3. For each of Tasks 01–04, confirm the starter has an unsolved goal.
   Replace the proof using the corresponding [solution](../course/browser/checkpoints/).
   Verify that the entire file passes without errors or warnings.
4. Paste Task 05. Read the actual reason Lean rejects `rfl`, then replace
   it with `decide` and confirm that the diagnostic disappears.
5. Check the slide 10 QR code from the back of the room. Keep the
   [direct link](https://live.lean-lang.org/) available.

## On the presenter laptop

Follow the [offline setup](offline-mode.md), then run the checks from the
repository root without relying on the network.

```bash
lean --version
./workshop browser check
```

Look for Lean 4.28.0 and
`BROWSER_WORKSHOP_OK (6 checkpoints; 5 expected starter rejections)`.
This checks the local files. The hosted editor runs independently.

Open the [presentation](../presentation/README.md) from disk. Print the
agenda or the notes on A4. Rehearse switching between the slides and the
editor without showing the solutions before participants have tried a task.
