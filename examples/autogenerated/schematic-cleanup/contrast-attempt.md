# Program attempt: preserve bright and dark photographic marks

## Purpose and type sketch before implementation

The existing dark-mark local contrast maps every positive residual to white.
This is suitable only as an explicitly lossy dark-on-light candidate. It can
erase white HMI letters against a dark screen. Extend the existing Idriç raster
operation so the foreground polarity is an explicit part of its meaning.

The domain values are an admitted original `Image`, bounded `Parameters`, and
`contrast_mode` with alternatives `dark_marks`, `bright_marks`, and `signed_marks`.
Dark and bright modes select negative and positive deviations from the local
mean. Signed mode retains both directions around an eight-bit midpoint of 128.
Channel values remain bounded to 0–255. All calculations use the existing
integer local mean and bounded radius, gain, and noise parameters.

Intended interfaces:

- `normalize_with_mode : Parameters → contrast_mode → Int → Int → Int`
- `enhance_with_mode : Image → Parameters → contrast_mode → IO (Either Text Image)`
- `enhance : Image → Parameters → IO (Either Text Image)` remains the legacy
  dark-mark operation, with unchanged arithmetic.
- `cleanup enhance-mode dark|bright|signed INPUT OUTPUT RADIUS GAIN NOISE`
  adds an explicit CLI operation and records its mode and formula.

Let the residual be source sample minus the clipped-neighborhood integer mean.
Dark mode keeps the existing formula: `max(0,255-gain*max(0,-residual-noise))`.
Bright mode uses `min(255,gain*max(0,residual-noise))`. Signed mode subtracts the
noise threshold from the residual magnitude, restores its sign, multiplies by
gain, adds 128, and clips to 0–255. A constant field becomes white, black, or
mid-grey respectively; these are display candidates, not recovered reflectance.

Pure functions select the mode and calculate bounded channel samples. IO reads
admitted source pixels, builds the existing local-background sums, allocates a
new raster, and writes an exclusively created candidate and provenance. The
original image is never mutated, and output coordinates remain source coordinates.
Invalid modes and parameters must fail before writing any output.

This slice deliberately uses an exact source crop before enhancement to keep
unrelated screen borders out of the selected view. It does not implement an
arbitrary validity mask or reflection separation. Crop boundaries clip local
neighborhoods and therefore affect the result. Blur, clipping, unknown glyphs,
and changing values across different photographs remain unresolved evidence.

## Intended verification

Use independently calculated bright/dark stroke fixtures, constant fields,
noise thresholds, opposite-sign deviations, clipping, and a non-square raster
whose corner neighborhood has a known sample count. Confirm unchanged source
pixels and identical legacy-versus-explicit-dark results. Independent appearance
verification and real-photo evaluation belong to their separate consumers.

## Compiler and execution boundary

Canonical compiler revision: `2bce7677f513d711875e978bd6f5ad28b9e54d58`, maintained
Chez host route. The verified compiler executable is
`/workspace/scratch/cacefc042759/toolchain/Idric/_/build/exec/idris2`.
The host is Linux x86-64. No Python, C, RefC, image generator, or alternative
image implementation is used. Existing buffer primitives remain the runtime
boundary. The pinned parser's documented ASCII subtraction exception is retained.

## Result

The first compile rejected the proposed capitalized choice type `ContrastMode`:
`Expected a lower snake_case choice type name, got: ContrastMode.` The accepted
implementation follows the canonical style with lowercase semantic choice names.
This was a naming correction, not a fallback or compiler change. The exact
initial diagnostic is retained in the local build receipt.

Implemented in `SchematicRaster.idric` and `Cleanup.idric`. `ContrastTests.idric`
contains the focused acceptance program. `Cleanup`, `ContrastTests`, and the
existing `RasterTests` compiled through the pinned compiler with exit status 0;
both acceptance programs executed with exit status 0.

The known-value 4×2 fixture contains one bright corner and otherwise uniform
background. Its four-sample corner produces bright output 120 and signed output
248; its six-sample adjacent neighborhood produces signed output 102. The
inverse dark-stroke fixture produces dark output 135 and signed output 8.
The tests also cover flat fields at every coordinate, both noise-threshold
endpoints, positive/negative signed clipping, invalid radius/gain/noise,
unchanged input pixels, preserved dimensions, and complete pixel equality of
legacy enhancement with explicit dark enhancement.

The CLI produced new bright and signed candidates from the public 2×2 synthetic
fixture. The signed provenance recorded its exact formula, mode, parameters,
identity coordinates, and neighborhood boundary. An unsupported mode exited 1
before creating either candidate or provenance. Reusing a destination exited 1
with `OUTPUT_EXISTS`. Existing raster admission, copy, crop, and dark-enhancement
checks passed again. These are implementation checks, not character-recovery or
reflection-separation acceptance.

Local build and runtime logs are under `_/build/hmi-checks/`; executables are
under `_/build/hmi-exec/`. Builds use separate `_/build/hmi-Cleanup`,
`_/build/hmi-ContrastTests`, and `_/build/hmi-RasterTests` directories. The
surrounding task records exact source/executable digests and photographic trials
separately.

## Fallback and language work

No fallback was needed. The existing semantic choice, bounded integer arithmetic,
and raster IO express this operation. The initial choice-name error was repaired
within the language's canonical syntax. No new compiler capability is claimed.
The earlier Unicode-minus parser gap remains outside this consumer change.
