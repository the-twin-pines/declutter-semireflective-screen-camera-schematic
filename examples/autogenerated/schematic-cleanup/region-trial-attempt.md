# Private region comparison

## Purpose and types

Compare an unchanged photographed text region with the dark, bright and signed
local-contrast operations implemented by Idriç. Keep the actual OCR transcripts
for every view, including failures, without promoting OCR confidence to truth.

Inputs are an absolute repository directory, the compiled Cleanup executable,
a source image, a fresh private output directory, a source rectangle, and
explicit radius/gain/noise integers. The rectangle has a left/top origin and
positive width/height in the decoded original's coordinates. Cleanup owns
rectangle admission and all pixel transformations.

The output is a private directory containing the original file, decoded P6,
unchanged region, candidate P6/PNG views, exact OCR output and provenance.
Source SHA-256, decoded SHA-256, rectangle and transformation parameters identify
the trial. The executable receipt includes the Chez launcher, compiled `.so`,
generated `.ss`, support library and material first-party sources. A launcher
hash alone would not identify its changing application payload. No guessed
text is an input to image processing or OCR.

The shell action is:

`compare_region : SourceImage → SourceRectangle → ContrastParameters → FreshPrivateDirectory → IO TrialRecord`

## Boundaries

The canonical runner is Grease. ImageMagick only decodes JPEG/other supported
raster input to P6 and encodes P6 to PNG; it performs no crop, enhancement,
resampling or deblurring. Idriç performs the crop and contrast. The separately
installed Tesseract executable is an optional comparison instrument, not a
replacement for the repository's retained PaddleOCR experiment. Its exact
version and trained-data digest are recorded when supplied.

Each invocation handles one original and one rectangle. Combining dynamic
screen values across photographs is outside the operation. The rectangle
must exclude the display border, bezel and camera watermark when they are not
part of the evidence. Rectangular clipping is not an arbitrary validity-mask
algorithm; all pixels inside the region contribute to neighborhood estimates.

The runner refuses an existing output directory, noncanonical input paths,
private-directory symlinks and private paths tracked by Git. It makes a new
copy of the original, retains command failures and rechecks source identity.
The original/candidate files are retained even if OCR returns no text.

## Execution

Execution and photographic observations are recorded separately in the
qualification record. A successful invocation means candidate files were
created from the stated original. Useful text recovery and glyph fidelity
require independent review and must not be inferred from process success.

The existing Idriç pixel path is available; no first-party Python or C fallback
is needed. A future Idriç process runner could replace this Grease orchestration
only after it preserves the same argument, failure and file-admission behavior.
