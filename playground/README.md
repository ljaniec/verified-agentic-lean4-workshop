# Work on a local copy

For local setup, follow the [offline guide](../docs/offline-mode.md). From
the repository root, copy a starter into the ignored `playground/current/`
directory. This example uses Task 01. If a copy already exists, save your
previous attempt elsewhere before confirming replacement.

```bash
mkdir -p playground/current
cp -i course/browser/starters/01_LifecycleResources.lean playground/current/Current.lean
./workshop browser check --task 01 playground/current/Current.lean
```

Lean should report an unsolved goal. Replace the final `skip` with your proof,
then repeat the check. Look for `BROWSER_TASK_OK 01`. Use the matching two-digit
number for each [task](../course/browser/README.md).

For Task 00, first check the supplied proof. Temporarily change the right
side to `n + 1` and run `./workshop browser check playground/current/Current.lean`
to see Lean's diagnostic. This form skips the comparison with the starter.
Restore the original claim and recheck with `--task 00`.

For Tasks 01–05, edit only the final proof after `:= by`. Keep the full
starter, including its comments and namespace. Store backups in
`playground/backups/` and keep participant work out of commits.
