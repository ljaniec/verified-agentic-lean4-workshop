# Troubleshooting

## Lean reports an error as soon as I paste a starter

Task 00 should pass unchanged. Tasks 01–04 leave an unsolved goal at `skip`.
In Task 05, `rfl` fails on purpose. Use the
[task guide](../course/browser/README.md) to work through the final proof.

If the first error appears earlier in the file, check that you copied the
whole **Raw** file, including `import Std`, and replaced all previous editor
contents. Avoid copying Markdown fences. Duplicate declarations usually mean
two tasks were pasted into the same editor.

## The cursor says “No goals” but an error remains

Read **All Messages** for the entire file after checking finishes. Return to
the first error. A proof can close one goal while another declaration still
fails. If a completed example fails, note the selected Lean version and the
first diagnostic. Compare with the [pinned local checker](offline-mode.md).

## I get “does not match the starter”

Check the two-digit task number. The local `--task` check compares the text
before the final proof and the closing namespace with the original exercise.
Even changes to comments or spacing there can matter. Save your proof, copy a
fresh starter and paste only your proof after the last `:= by`.

## The local command cannot find Lean or reports a different version

Run `elan show` from the repository root. Check that the selected toolchain
matches [lean-toolchain](../lean-toolchain) and that a shell or directory
override is not selecting a different one. Follow the
[offline setup](offline-mode.md) while connected to install the pinned version.

## The browser or network is unavailable

Use the [prepared local copy](offline-mode.md). If only the presenter has
Lean installed, follow the projected examples. No AI service is required.
