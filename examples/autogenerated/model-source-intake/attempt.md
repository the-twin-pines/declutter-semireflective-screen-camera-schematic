# Pinned model source inspection and a private UVDoc run

## Purpose and boundary

This shell program inspects four explicitly pinned upstream source trees and
invokes UVDoc's existing, unmodified demonstration program on a private copy of
an input image. Grease owns process orchestration and evidence collection. It
does not implement image processing or substitute a Python or Bash wrapper for
Grease. The upstream model is Python and remains an explicit external program.

The first useful result is a reproducible attempted invocation whose input is
preserved, even when the model's dependencies are missing. An output image is
only a candidate: no optical, label, geometric or connectivity acceptance is
implied by successful execution.

## Type and effect sketch

- `canonical_repository_root`: an existing absolute directory whose spelling
  equals its resolved path and whose Git toplevel is that same directory.
- `pinned_model_source`: a nested Git toplevel with the specified HEAD, staged
  gitlink, staged submodule path/URL, origin URL, license and clean worktree.
- `original_image`: an existing canonical regular file with a supported filename
  extension and an independently recorded byte digest.
- `fresh_private_run`: a nonexistent direct child of the canonical repository's
  `.private/model-comparison/runs/` directory, ignored by Git. Existing paths,
  symbolic links, path escapes and control characters in path records reject.
- `model_attempt`: a source/checkpoint identity, exact input copy, process
  environment, Python version, installed-package inventory, stdout/stderr,
  process status and post-attempt original digest; possibly an output image.

`inspect_sources : repository_root -> checked_sources or failure` reads files
and Git metadata without network requests or writes.

`run_uvdoc : checked_sources × python_executable × original_image ×
fresh_private_run -> model_attempt` performs filesystem and process effects.
It never edits upstream code, installs packages, downloads weights, or changes
the original. Original-copy equality and the post-attempt original comparison
are runtime checks, not compile-time proofs. The supplied checkpoint is already
tracked by UVDoc; its expected SHA-256 is checked before execution.

The run directory is exclusively created after validation. Input/output and
failure logs remain there. This is a single-host, trusted-local-filesystem
procedure; it does not claim race resistance against another process replacing
validated path components during execution.

## Grease execution identity

Verified host: Linux 6.18.57 x86_64. The available Grease entrypoint is
`/workspace/scratch/e02d7b507a7c/grease/bin/grease`, a launcher for the adjacent
native YSH engine. It reports Oils 0.37.0 and source revision
`5651cf97a1b5042f24f14112a7ade9a1518eb0bc`, matching the `source/` gitlink of the
inspected Grease repository revision
`ba869518c7d850de6c47d8c6234654575e264e6c`.

Engine SHA-256:
`7e31cd05b7a9d8fb2a4a9e003a7f3fcb0159138506d17f0fb28da8cbe22aa85c`.

Direct execution encountered LeakSanitizer's ptrace-host limitation. The scoped
environment setting `ASAN_OPTIONS=detect_leaks=0` permits execution. This is
not a sanitizer acceptance claim. No D implementation was exercised.

Harmless preliminary probes established ARGV indexing and length checks,
array argument splicing, spaces and Unicode in arguments, required-file and
required-executable guards, command-failure propagation, pipeline-failure
propagation and undefined-variable failure. A bracket-glyph probe rejected
under YSH's default `no_parse_dbracket`; these scripts use `test` instead.

## Invocation contract

`inspect.grease REPO_ROOT` requires one canonical absolute repository root.

`run-uvdoc.grease REPO_ROOT PYTHON INPUT NEW_RUN_DIRECTORY` requires canonical
absolute paths for the repository and existing input, plus the fresh private
run path described above. PYTHON must be an absolute executable path with a
canonical parent directory; its final component may be a symlink. The runner
invokes that supplied entrypoint unchanged so Python can discover its virtual
environment. Both the entrypoint and resolved engine are recorded, together
with `python -m site` output. The runner uses CPU visibility only, disables
bytecode writes and records both settings. It invokes upstream `demo.py` with explicit
`--ckpt-path` and `--img-path`; the input copy is `source.<original extension>`
and the upstream output is `source_unwarp.png`.

The scripts resolve required host utilities to absolute executable paths.
The runner requires a nonempty regular output and independent ImageMagick
`identify -regard-warnings` decoding as PNG before reporting a candidate.
Decoder status and raster description are retained. This validates the image
container, not its geometry, text, circuit content or correspondence to input.
No authentication or network access is needed. The runtime environment and
upstream dependencies must already exist. UVDoc's current loading code does not
set `map_location`; CPU checkpoint compatibility is therefore an unqualified
boundary until the real invocation reaches and passes that code.

## Validation and remaining language work

Executed on 2026-11-30 through the exact Grease runtime above:

| Check | Observed result |
| --- | --- |
| Parse all three Grease files | PASS |
| Inspect four registered source pins, clean worktrees, licenses and bundled checkpoint | PASS |
| Missing argument, missing input and output outside the private prefix | Rejected with exit 2 before run creation |
| Reuse an existing run directory | Rejected with exit 2; existing metadata SHA-256 unchanged |
| Invoke unmodified UVDoc on the existing 23-byte synthetic PPM | Upstream exit 1: `ModuleNotFoundError: No module named 'cv2'` |
| Source copy and post-failure original | Same SHA-256; original unchanged |
| Private run and copied file permissions | 700 and 600 respectively |
| Inspect upstream trees again after attempted invocation | PASS; no generated source-tree caches |
| Preserve an ordinary virtual environment's Python symlink entrypoint | PASS; `python -m site` includes that environment's own site-packages directory |
| Independent decoder invocation on the existing synthetic PNG | PASS, PNG 2x2 |

The ordinary test environment was created with the installed Python's
`-m venv --without-pip`; no packages were installed or downloaded. Its entrypoint
resolved to the common Python engine but was invoked through its own `bin/python`
path. The version and site inspection succeeded. Its package-inventory attempt
failed because pip was deliberately absent; that status was retained separately
from the actual upstream import failure. Another invocation using the installed
Python recorded a successful package inventory and the same missing-cv2 failure.

Original and copied synthetic input SHA-256:
`f372049e5e464a2ae81091479f8262d18197998dccece77720f7ede7b85ccc28`.

No real photograph was passed to UVDoc. The model did not reach inference, and
no model-produced image exists. CPU checkpoint loading, output-generation and
the successful-inference branch remain NOT_RUN. Optical, label, geometric and
connectivity acceptance remain NOT_RUN. The independent decoder check is a
format-boundary check on an existing fixture, not simulated model success.

An initial parse rejected the shell-style indexed expansion
`var license_path = "$source_root/${fields[3]}"` with
`POSIX shell arithmetic isn't allowed (no_parse_sh_arith)`. The source now
binds `fields[3]` as a Grease expression before interpolating the resulting
string. This was an incorrect syntax choice, not a missing language feature.

The initial extension guard `extension not in ['png', ...]` parsed but execution
rejected it with `RHS of 'in' should be Dict, got List` (exit 3), before creating
the run directory. The maintained source uses explicit list iteration and
string equality, which the same runtime already exercises for source records.

Review corrected an overly strict initial Python-path requirement: resolving a
virtual-environment interpreter before invocation loses its environment
discovery. Only the final executable symlink is now allowed; the parent must
remain canonical, and the supplied entrypoint and resolved engine are recorded
separately. A real ordinary virtual environment exercised this correction.

The narrow Grease process/file boundary has no established blocking language
gap. Missing upstream ML runtime packages are external dependencies, not a
Grease defect and not grounds for pretending that an inference ran.
