# Run the workshop offline

[Lean Web](https://live.lean-lang.org/) needs a connection. With the workshop
files and the pinned Lean toolchain installed, a local editor and terminal
can run the same exercises offline.

## Prepare while connected

Use Bash, Git, Python 3.11 or newer and [elan](https://github.com/leanprover/elan).
On Windows, run the shell commands in WSL. If you have a checkout already,
start at the toolchain installation step in its root directory.

```bash
git clone https://github.com/ljaniec/verified-agentic-lean4-workshop.git
cd verified-agentic-lean4-workshop
elan toolchain install leanprover/lean4:v4.28.0
./workshop browser check
```

The six standalone tasks import `Std`, which ships with Lean. No extra Lean
packages, Python packages or model downloads are needed. Check for
`BROWSER_WORKSHOP_OK`. Keep the [presentation files](../presentation/README.md)
on the same machine and repeat the check offline.

## Demonstrate a repair

From the repository root, copy Task 05 to a local workspace. The `-i` option
asks before replacing a previous attempt. If you decline, save the previous
file elsewhere before continuing.

```bash
mkdir -p playground/current
cp -i course/browser/starters/05_AgentRepair.lean playground/current/Current.lean
./workshop browser check --task 05 playground/current/Current.lean
```

The first check **should fail** at the final `rfl`. Open the copy in an editor,
replace just that tactic with `decide`, save and rerun the same check.

```bash
./workshop browser check --task 05 playground/current/Current.lean
```

Look for `BROWSER_TASK_OK 05`. Use `./workshop browser list` to find the other
starters. For each exercise, select the matching task number when checking
your work. The [local exercise guide](../playground/README.md) gives another example.
