# Native contrast witnesses

## Purpose and boundary

Check whether an explicitly observed stroke retains its source polarity and
enough local contrast after cleanup. A bright screen glyph must remain brighter
than its sampled background; a dark printed glyph must remain darker. These are
point witnesses, not a recognition score or proof that every character survives.

The older `coverage-v1` format requires an observed conductor and a marking. That
is appropriate to its schematic slice but not to a text-only screen crop. This
companion uses a dedicated native-coordinate format and reuses the existing
decoded-source SHA-256 admission and bounded raster implementation.

## Type sketch written before implementation

- `stroke_polarity`: `dark_stroke` or `bright_stroke`, selected explicitly.
- `ContrastRegion`: a named, nonempty rectangle inside one decoded original.
- `ContrastProbe`: a stroke point and nearby background point, selected RGB
  channel, and the frozen RGB values at both original points.
- `ContrastManifest`: source dimensions and decoded P6 SHA-256, nonempty named
  regions, and probes inside their associated region.
- `parse_contrast_manifest : Text → Either Text ContrastManifest` performs all
  bounded text, dimension, coordinate, channel, digest, and dependency admission.
- `verify_native_contrast : stroke_polarity → ContrastManifest → Image → Image →
  IO (Either Text ())` compares source and candidate samples directly. It never
  calls the enhancement operation or its local-mean arithmetic.
- `verify_input_digest` authenticates the entire decoded P6 before loading the
  source in the CLI. The verifier does not accept a filename or matching shape
  as source identity.

The original directed difference must be at least 8 byte levels. Candidate
difference must be at least `max(8, ceiling(original_difference / 2))`, in the
same direction. Reversal, erasure, weak source evidence, changed frozen RGB,
wrong shape, and empty evidence are errors. All arithmetic is bounded integer
arithmetic; no floating-point numeric representation is introduced.

## Effects and invariants

The checker reads a manifest and two P6 images and prints its scoped finding. It
does not modify source or candidate files. There is no translation, resampling,
multi-image fusion, OCR inference, or generated content. A separate `sample`
command prints original RGB values to help prepare annotations; it performs no
acceptance and does not decide which points constitute a valid stroke.

The manifest accepts at most 64 KiB, 64 unique region names, and 256 probes.
Every region needs a probe. Both probe points must lie in that region. Source
and candidate dimensions must equal the frozen source dimensions.

## Runtime and qualification

Target: existing Idriç/Chez host path, compiler revision
`2bce7677f513d711875e978bd6f5ad28b9e54d58`. Use the verified built compiler and
runtime paths documented in `qualification-commands.txt`, with separate build
directories for this companion. No Python, generated-C, or RefC fallback.

`ContrastWitness.idric` and `ContrastWitnessTests.idric` compiled and executed
through that exact Idriç/Chez path. The synthetic suite passed 24 assertions:
the known public fixture's SHA-256, wrong-source digest rejection, positive
bright/dark strokes, exact contrast thresholds, erased/reversed candidates,
wrong source polarity, faint original evidence, frozen RGB mismatch, native
shape admission, nonempty evidence and bounded manifest dependencies. The
sample command independently read RGB `65,66,67` from pixel `(0,0)` of the
existing public `photo-review-original.ppm` fixture.

The test executable takes the path to that public fixture as its sole argument.
Its expected SHA-256 is frozen in the test source. Runtime logs are
`_/build/checks/contrast-witness-tests.log`; separate compiler logs have matching
`contrast-witness-build` and `contrast-witness-tests-build` names.

Two initial compiler failures were preserved in the build logs. The `choice`
syntax requires a lower snake_case type name, so the initial `StrokePolarity`
sketch became `stroke_polarity`. The pinned compiler has no visible definition
of `∘` for the manifest traversal, so explicit lambdas express that operation.
Neither correction introduces a fallback language or backend.

These results establish source admission and bounded point-witness decisions.
Photographic character acceptance remains separate.

## Command and manifest grammar

`contrast-witness dark|bright MANIFEST ORIGINAL.pnm CANDIDATE.pnm` authenticates
the source, checks native dimensions and evaluates all frozen probes.
`contrast-witness sample ORIGINAL.pnm X Y` prints a tab-separated
`sample X Y R G B` row for annotation, without declaring acceptance.

The manifest consists of the following whitespace-separated records. Comments
begin with `#` and blank lines are ignored. Names have no whitespace.

| Record | Fields |
| --- | --- |
| Version | `version contrast-witness-v1` |
| Source | `source WIDTH HEIGHT DECODED_P6_SHA256` |
| Region | `region NAME LEFT TOP WIDTH HEIGHT` |
| Probe | `probe NAME MARK_X MARK_Y BG_X BG_Y CHANNEL MARK_R MARK_G MARK_B BG_R BG_G BG_B` |

`CHANNEL` is exactly `r`, `g` or `b`. Each region is inside the native frame;
both probe points are inside their associated region. Declared polarity refers
to the source stroke. A signed enhancement is therefore checked with `bright`
for its bright source marks or `dark` for its dark source marks, rather than
with an inferred polarity or absolute difference.

## Language work exposed

No new language capability is required by the design. The existing inherited
buffer and process boundaries remain explicit. A later native SHA-256 primitive
could replace the external `sha256sum` admission boundary only after matching
known digest vectors and wrong-source rejection are executed.
