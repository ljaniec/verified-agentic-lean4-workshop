# Security and trust

The workshop needs no credentials or model service. Copy only public exercise
text into Lean Web or a hosted assistant. Keep private attempts and diagnostic
logs in ignored directories such as `playground/current/` and `logs/`.

## Running Lean locally

Lean can execute code during elaboration, including code from imports. Review
files and dependencies before running them. The local checker has a timeout
and a scanner for common proof bypasses. Neither provides a sandbox.

`./workshop browser check --task 01 FILE.lean` checks the starter text through
the final `:= by` and the closing namespace, then scans and compiles the file
with the pinned Lean version and warnings treated as errors. Use the actual
task number. Without `--task`, a file can compile even if its claim changed.

A successful proof establishes the stated property under the model's
assumptions. Engineers still need to validate those assumptions against the
system.

## Reporting problems

Report suspected vulnerabilities privately to the maintainers. Include the
affected commit, tool versions, and a minimal reproduction with sensitive data
removed. Keep credentials, private code, and participant details out of issues
and pull requests.
