# Exact recovery from photographed schematics and industrial displays

Status: PROPOSED, NOT IMPLEMENTED, NOT EXECUTED.
Prepared 2026-12-01. This proposal must be reviewed before repository changes.
No new checkpoint acquisition, runtime qualification, inference, reference annotation,
photographic acceptance, or connectivity acceptance is claimed.

## Decision and inspected source

Evaluate literal electrical labels, numerical readings, punctuation and supported
conductor relationships from each individual exposure. Keep the unchanged crop
available in every comparison. Image attractiveness and OCR confidence are diagnostics;
neither establishes correctness.

Inspected repository:
https://github.com/the-twin-pines/declutter-semireflective-screen-camera-schematic

Inspected the-twin-pines/declutter-semireflective-screen-camera-schematic PR #11, “Preserve bright screen text and compare private contrast candidates”:
https://github.com/the-twin-pines/declutter-semireflective-screen-camera-schematic/pull/11
Head: 0f3713584c64708aa9d1469a953ad19bf6cf7504.
Base: work/model-comparison-sources at 4f7cc5b4074f6b99777cd2eb1243affbebd55de7.

Inspected the-twin-pines/declutter-semireflective-screen-camera-schematic PR #10, “Add pinned vision model sources and private UVDoc test runner”:
https://github.com/the-twin-pines/declutter-semireflective-screen-camera-schematic/pull/10
Head: 4f7cc5b4074f6b99777cd2eb1243affbebd55de7.
Base: work/inspectable-cleanup at e8d0a43c53f9b4511d4ace18f8aa1767780a567e.

Both were open and unmerged at inspection; the contrast change was draft.
These identities describe source inspection, not new execution receipts.
No AGENTS.md or STYLE.md appeared in the inspected tree; verify again before work.

The five-photograph, seven-region contrast trial is development evidence. The
selected-pixel contrast checker does not establish complete glyph fidelity.
Its native-coordinate contract cannot directly qualify a spatially warped output.
Keep the earlier faint-mark failure and historical qualification records unchanged.

## Current availability

| Component | Source/checkpoint record | Execution boundary |
| --- | --- | --- |
| Unchanged crop and Idriç dark/bright/signed | Existing Idriç/Chez implementation and private comparison runner | Historical private development execution exists; new pilot NOT_RUN |
| Tesseract | Historical run records 5.5.0, local English traineddata, executable/data hashes | Existing OCR baseline, eng/PSM 6/one thread; not per-character calibration |
| Planar projective correction | Existing Registration is similarity; PaperMesh is piecewise affine | New single-exposure homography adapter and independent geometry checks required |
| UVDoc | Source pin 4c9b82b537057aff2526e6dd118a847cdd072e82; bundled 32,158,393-byte checkpoint, SHA-256 7e90861b8a516eb4bc51f84bd889cb77275743d2d1d3ca8091951ec9f2b7da23 | Recorded invocation blocked by missing cv2; checkpoint load and successful output NOT_RUN |
| NAFNet GoPro width-32 | Source pin 2b4af71ebe098a92a75910c233a3965a3e93ede4; official weight link only | Checkpoint NOT_ACQUIRED; runtime/inference NOT_RUN |
| NAFNet SIDD width-32 | Same source pin; separate denoising configuration and weight link | Checkpoint NOT_ACQUIRED; runtime/inference NOT_RUN |
| PaddleOCR | Source pin a040ff0a8bc90ae95d730d3005d190787ff32d6d, v3.3.1; PP-OCRv5_mobile_det and en_PP-OCRv5_mobile_rec intended | Both checkpoints NOT_ACQUIRED; runtime/inference NOT_RUN |
| PaddleX | Source pin 0e27be0ea79bb999db2906a2ff45b68be65fd868, v3.3.1 | Inference dependency; not an additional acquired recognition model; offline execution unqualified |

These are checked-in records, not a fresh inventory of another execution host.
Missing arms remain in the experiment ledger with their actual blocking stage.
A source pin, weight digest, successful load, valid image, exact reading and accepted
conductor assertion are distinct achievements.

## References established before candidate inspection

Maintain two separate annotations:

1. What the field or drawing actually says, if independently established.
2. What this particular original exposure supports.

A correct digit predicted beneath an opaque obstruction may be a correct guess.
It is not demonstrated recovery from that photograph.

For each field retain a literal transcription or unresolved span, original digest,
native bounds, exposure identity, reference source/revision, annotator provenance,
and the basis of adjudication. Two readers transcribe independently without seeing
candidate outputs. Resolve disagreements using independent evidence. Agreement
between guesses is insufficient. Agent inspection must be labeled agent inspection;
it must never be described as human verification.

Static content may be checked against an authoritative drawing of the same revision
or a separate clear photograph of the same physical label. Verify page identity,
device identity, handwritten amendments and revision. Such a reference establishes
content; it does not establish that every mark is visible in the test exposure.

For changing readings, only evidence demonstrably tied to the same exposure/display
event may establish the reference. A controller log requires verified timing,
display latency, scaling, units and rounding. A nearby timestamp is insufficient.
A later close photograph cannot supply an earlier digit. If there is no reliable
same-event reference, retain REFERENCE_UNRESOLVED and exclude that field from exact
accuracy denominators while reporting the excluded count. If a display transition
makes the photographed number incoherent, do not manufacture a single value.

Assess exposure support from the original before candidate inspection:
SUPPORTED, AMBIGUOUS, MISSING, or UNASSESSED, at symbol/span/mark/path level.
MISSING needs an observed cause such as complete occlusion, clipping or absent
coverage. A reader's inability to decipher a field alone does not prove that the
image has no recoverable signal. SUPPORTED concerns the distinguishing source
signal, not whether the incumbent OCR succeeds. Preserve ambiguous cases; raw
exact improvements there may be reported while source-supported acceptance remains
unresolved. Do not upgrade support solely because a cleaned output agrees with truth.

A diagram reference describes the drawing, not verified current-machine wiring.

## Development, calibration and sealed photographs

All already examined photographs, crops, duplicates and closely related page/device
views remain development material. Never turn the old seven regions into held-out
evidence by changing filenames, crops or enhancement parameters.

Proposed bounded pilot, subject to actual access:

- Twelve previously unseen capture groups, with two photographs per group:
  twenty-four new photographs.
- Six groups for calibration and six sealed test groups.
- Each split contains three schematic groups and three HMI groups.
- The sealed test therefore contains twelve exposures in six separately allocated groups.
- Plan at least sixty independently referenced test text fields and thirty supported
  connected plus thirty supported disconnected local conductor assertions. These
  are annotation quotas, not power calculations or reliability guarantees.

Paper groups are drawing/page identity plus revision, with related views, duplicates
and bursts together. HMI groups are device plus screen layout/template, with related
sessions and bursts together. Shared templates that would leak the same answers
must not cross splits in the primary unfamiliar-layout experiment. Dynamic exposure
identity remains separate within a group. Grouping controls dependence; it does
not prove that groups are statistically independent. An UNSEEN_DEVICE claim requires
device identities themselves to be disjoint across splits. A shared device with
new layouts belongs to a separately declared SAME_DEVICE_NEW_LAYOUT stratum.

If the available material only supports new sessions of an already seen device,
declare a separate SAME_DEVICE_NEW_SESSION stratum. Do not call it unseen-device
evidence. Record quota shortfalls and unavailable references; do not silently relax
grouping, replace difficult fields, or borrow development photographs.

Before any sealed outputs are opened, freeze private digests for the group split,
target regions, references, support annotations, candidate configurations, thresholds,
geometry tolerances, synthetic seeds and scorer revision. Select targets from
originals, not successful candidate outputs. Include legible controls, difficult
regions, blank/absent-mark controls, both polarities, small punctuation, oblique
views and faint marks. Count failed detections and failed executions.

Use development for choosing configurations and candidate chains. Use calibration
for the final abstention operating point. A change prompted by sealed results creates
a new experiment version; the exposed test set becomes development evidence.
No model fine-tuning is included in this pilot.

## Comparison matrix

The candidate manifest is candidates.tsv. Evaluate single stages first:

- U: unchanged decoded native crop.
- C-dark, C-bright, C-signed: the existing Idriç operations with frozen parameters.
- H: a planar homography measured from the original, with independent geometry checks.
- UVD: UVDoc paper dewarping, once its runtime and geometry export are qualified.
- N-G: NAFNet GoPro width-32 deblurring.
- N-S: NAFNet SIDD width-32 denoising.

NAFNet denoise and deblur remain separate hypotheses. UVDoc is eligible for
predeclared paper regions; it is not automatically substituted for flat-HMI
perspective correction. Eligibility is frozen before examining results.

The historical baseline crops first and enhances with neighborhoods clipped at
that crop. Preserve that behavior. Whole-image processing followed by cropping,
extra model context, a halo, scaling or padding defines a separately named arm.
Keep logical field coverage comparable and record the exact context supplied.
Run geometry on an admitted page/panel context, then map the same target fields.
Do not crop a page-dewarping model to an arbitrary tiny character patch.

Recognize each eligible raster with:
- The incumbent Tesseract configuration, preserving its historical settings.
- Paddle English recognition with en_PP-OCRv5_mobile_rec and explicit local weights,
  after qualification.

Use a fixed-field recognition track with the same independently selected regions.
Separately run full-field detection plus recognition using PP-OCRv5_mobile_det and
the English recognizer. Freeze matching between detections and target fields;
missed, duplicate and spurious detections count. Correct text on supplied crops
does not establish detection performance.

Disable Paddle document orientation, document unwarping and text-line orientation
for the baseline; record required recognizer resizing/normalization. Additional
preprocessing, dictionaries, regex repair or electrical vocabulary correction
belongs in a separately declared hypothesis. Raw OCR is always retained first.

At most two composed chains may be selected using development, for example
H followed by N-G or H followed by a specified contrast mode. Freeze their order,
parameters, eligibility and decision rule before calibration/test. Publish all
eligible arm results and failures. Never choose the correct-looking answer per
test field using its reference. An oracle best-of-all-outputs score, if calculated
for diagnosis, must be labeled an unattainable oracle and cannot be the headline.

All processing arms consume one exposure. No multiframe fusion, numeric stitching,
averaging, or selection of digits from another photograph is admitted, even when
the static fault message is unchanged. The two photos in a group are separate tests.

## Geometry and support

Declare source/output dimensions, original orientation, inverse mapping, coordinate
conventions, interpolation, quantization, output density, crop/context and validity.
Keep invalid padding and unsupported regions explicit; they are not blank background.

Geometric sampling validity and exposure evidence are separate records. A valid
sampling footprint may still contain clipped glare or ambiguous strokes. Geometric
validity cannot upgrade exposure-support status; both requirements must hold for
source-supported qualification.

For homography, separate fitting landmarks from withheld evaluation landmarks.
Use distinctive landmarks, not repeated rungs alone. Freeze source-coordinate
tolerances using measured stroke/gap widths and annotation uncertainty. Do not reuse
the historical universal-looking squared-error threshold as a new general rule.
If uncertainty exceeds the budget needed to distinguish adjacent traces, leave
that region unqualified. A corner fit alone is not evidence for accurate interior
geometry on bent paper.

UVDoc's saved raster does not itself provide the required grid receipt. Add a
bounded export of its predicted grid and sampling conventions. Validate out-of-frame
coordinates, folds, collapsed regions, boundaries and source support. Its bilinear
sampling is not exact selected-original-pixel replay. Record the sampling footprint
for interpolated samples and test geometry independently.

Reuse existing admission, raster, fresh-file and source-map structures where
semantically valid. PaperReplay proves selected-pixel provenance, not correct
registration or a correct join. Registration and PaperMesh must not be relabeled
as full homography implementations.

For learned restoration, record spatial lineage and the original alongside the
output. Newly synthesized pixel values cannot be labeled original observations.
If source mapping is unavailable, text/image results may remain diagnostic, but
source-mapped connectivity acceptance stays UNRESOLVED.

## Character and span decisions

Predictions are frozen before the scorer receives references. Represent literal
symbols separately from ASSERTED, ABSTAINED_CHARACTER, ABSTAINED_SPAN,
FIELD_NOT_DETECTED and EXECUTION_FAILED. A question mark may be actual punctuation;
it must not double as the uncertainty code.

Preserve case, leading zeros, decimal separators, signs, colons, slashes, suffixes,
unit glyphs and significant spacing under a frozen transcription alphabet.
No automatic punctuation stripping, case folding or numeric coercion may rescue
an exact-match score. State any genuinely indistinguishable reference alternatives.

An uncertain span may have unknown length. Do not supply a one-character slot when
the image might contain a digit, two digits, punctuation or nothing. Alternatives
such as 3/8 remain an abstention. Partial reference truth cannot qualify a whole
field as exact.

Tesseract word confidence is not per-character confidence. If a recognizer lacks
qualified symbol alignment or symbol decisions, retain its raw text and abstain
over the unresolved span in the accepted-output layer. Character decisions may
use an independently tested alignment/evidence procedure, frozen calibration
thresholds and transform validity; they must not access sealed reference text.
Agreement across engines or processing variants does not itself certify a symbol.

Keep automatic decisions and human-reviewed decisions as different tracks. For
human reading comparisons, do not have the same reader see several variants of
one field and count subsequent readings as independent: a legible variant reveals
the answer. Use independent readers or make frozen OCR the primary paired result.
Reference adjudicators must not build truth from cleaned outputs.

## Metrics and denominators

Report each pipeline's raw OCR and accepted-output layer separately. Keep all
scheduled fields and stages in operational coverage totals, including failure.
Explicitly state reference-known, reference-unresolved, eligible and missing counts.

| Quantity | Definition |
| --- | --- |
| Literal exact field recovery | Exactly correct complete fields / all fully referenced eligible fields |
| Supported exact field recovery | Complete exact fields with source support for every required symbol / the same fixed denominator |
| Asserted field coverage | Complete asserted fields / all fully referenced eligible fields |
| Error among asserted fields | Complete wrong fields / complete asserted fields; undefined when none are asserted |
| Raw character error | Substitutions + deletions + insertions, divided by reference symbol count |
| Accepted-character recovery | Correct asserted reference positions / known reference positions |
| Character decision coverage | Correct + wrong asserted reference positions / known reference positions |
| Error among emitted symbols | Wrong substitutions + insertions, divided by asserted symbols in reference-known evaluation regions |
| Abstention | Explicit abstained positions/spans and fields, separately from omissions, missed detections and runtime failure |
| Exposure-support accounting | Assertions in MISSING spans are unsupported by this exposure; AMBIGUOUS and UNASSESSED remain separate unresolved/unassessed classes, each with counts and denominators |
| Reference shortfall | Unresolved fields/characters excluded from exactness, with causes and counts |

Freeze alignment and tie breaking in the scorer before evaluation. Do not align
unknown spans opportunistically to benefit the candidate. Count insertions separately
from assigned reference positions; never let inserted symbols inflate coverage.
All-abstain produces zero recovered fields and undefined asserted risk, not PASS.
Raw character error is evaluated only where reference alignment is established;
unknown reference spans cannot be counted as correct output. Missing weights or
unexecuted inference receive no invented accuracy score. Show availability and
scheduled-field yield alongside conditional accuracy of executed arms.

Retain pairwise gains and losses versus U for the same exposure and field. Report
per-group and per-stratum counts, especially numeric/punctuation fields; long easy
labels must not hide a wrong sign or digit. The six sealed groups are the units of analysis for this pilot; grouping alone
does not prove independence. Fields, characters and two exposures within a group
are nested observations. Record shared-device/template dependence explicitly. Avoid a precise population reliability
claim or pixel-level confidence interval from this sample.

Compare operating points chosen on calibration. Report coverage versus error
with the frozen point marked. Additional threshold curves on the sealed set are
descriptive and cannot retroactively select a deployment threshold.

## Invented marks

Distinguish recognition errors, restoration changes and unsupported claims.

1. OCR insertion rate: added symbols per 100 independently known reference symbols,
   with raw insertion counts. A wrong replacement digit is a substitution.
2. False image-mark rate: eligible preannotated negative sites containing at least
   one false mark of the specified kind / all eligible audited negative sites.
   Count each site once in this rate. Include decimal points, minus signs, changed
   glyph strokes, punctuation, suffixes and junction dots.
3. False conductor-connection rate: predefined supported-disconnected local pairs
   incorrectly asserted connected / all such eligible pairs. Count each pair once;
   duplicate assertions are a separate error. Report false negatives and abstentions.
4. Exposure-support classes: assertions in MISSING regions are unsupported by the
   recorded exposure. Assertions in AMBIGUOUS regions have unresolved support;
   assertions in UNASSESSED regions have not been assessed. Correct readings from
   ambiguous regions remain measured literal improvements while source-supported
   qualification is unresolved. Unknown truth or support does not prove invention.

Preannotate absent-mark sites and blank regions without seeing candidates. For
real photographs, audit the whole target glyph/field regions and report the audited
scope. Additional false marks discovered outside preregistered negative sites are
reported separately, with the number of whole fields audited; they do not enter
the site-rate numerator. Sparse negative sites cannot establish that an entire
image has no invented marks. Register first using independently checked geometry. Ordinary resampling
differences are not invented marks.

Synthetic clean targets may support exhaustive foreground/background measurements
after a predeclared geometric tolerance. Also test paired counterfactuals differing
only in one decimal point, sign, digit stroke, junction dot or intentional gap.
Use the same degradation on each member. Include implausible/random identifiers
and blank crops to test whether familiar electrical patterns are being filled in.

## Separate conductor continuity experiment

Reconcile the already specified VerifyOverlap and VerifyTopology work in
../../../docs/earth-independent-verification-v1.md; these verifiers do not yet
exist in the inspected tree. This pilot implements local topology and independent
single-exposure geometry checks. Multi-photograph overlap implementation remains
deferred because no fusion is in scope. Do not introduce a competing whole-netlist project.

Freeze independent local ports, terminal identities, conductor corridors,
junction membership, crossings, required separations, gaps and unknown regions.
Components delimit conductor segments under the declared drawing convention;
a contact, resistor or other symbol must not silently become a wire.

Every asserted connection needs support for the relevant path, not two matching
endpoints. Missing coverage cannot establish disconnection. Local separation in a
fully witnessed window differs from global terminal disconnection, which needs
coverage sufficient to exclude an alternate route. Keep CONNECTED, DISCONNECTED
and UNKNOWN explicit, and do not infer across an unknown seam.

Evaluate missed/broken conductor paths, missing junction arms, false bridges,
invented junctions at crossings, filled contact gaps, merged parallel wires and
wrong terminal attachments. Report exact local graph agreement, positive-pair
recall, false-positive rate on frozen negative pairs and unknown coverage.
Do not flood the denominator with unrelated disconnected terminal pairs.

The candidate graph must be obtained from the candidate by a declared independent
reader/verifier or frozen extractor. Copying the reference graph and checking it
against itself is not evaluation. A verifier may reuse image parsing and identity
admission, but its decisions must not call the production enhancement/segmentation
function as their own oracle.

Use synthetic controls that preserve the old contrast probes while changing a
digit or severing/bridging a wire elsewhere. Include wrong-source identity,
repeated-rung misregistration, one-pixel gaps, nearby text/reflections, removed
junction dots and unsupported paths. Text success cannot approve connectivity.

## Processing failure versus a better photograph

| Observed cause | Next action |
| --- | --- |
| Source preserves a mark that contrast/restoration erases | Reject or repair processing; retain the original; no retake needed for this finding |
| Original is readable but OCR substitutes a character | Repair or abstain in recognition; preserve the source reading |
| Moderate perspective, mild blur or noise retains discriminating detail | Evaluate bounded geometry/restoration; exactness still needs reference support |
| Relevant channels clipped, opaque occlusion, or critical region outside frame | New photograph with a different angle/light or complete coverage |
| Distinguishing strokes are undersampled or irretrievably merged | Closer, steadier, more perpendicular capture with overlap and context |
| Conductor continuity crosses an unseen region/seam | Capture the whole path and distinctive overlap; leave the connection unknown |
| Display scan/refresh transition prevents one coherent numeric reading | New exposure-specific capture; never fuse digits from successive values |
| Region not yet inspected or all tested OCR fails | Inspect the original and diagnose the cause; failure alone does not prove missing information |

If two different critical marks remain compatible with the retained evidence,
further processing cannot establish which was present merely by making one
plausible. Request new evidence where acquisition can resolve that ambiguity.
A later dynamic reading remains a new observation.

Export bounded requests through the existing PhotoRequests/PhotoReview interface.
Preserve its processing-loss distinction and add exposure-specific guidance.

## Private execution and receipts

Reuse compare-region.grease, run-uvdoc.grease and source-contract.grease.
Compose them; do not rewrite their established admission behavior merely to
standardize names. A coordinator may create separate fresh children in their
existing admitted private roots and reference them through a private ledger.

All originals, crops, restored images, OCR output, annotations, grids, masks,
geometry plans, paths, filenames and per-photo receipts stay outside public Git
and CI. A dot folder alone is not privacy. Preserve ignored/untracked checks,
fresh canonical nonsymlink paths, 0700 private directories, exclusive creation,
failure retention, and before/after original and staged-copy hashes.

Use public synthetic fixtures only in CI. Do not upload a real photograph or
its OCR as an artifact, cache, job log, model-host request or hosted demo.
An explicitly reviewed public qualification summary may contain aggregate
counts and status, never identifying private content.

Stage runtimes, caches and separately acquired weights outside pinned source
submodule worktrees. The source contract rejects changed, untracked and ignored
files. Preserve upstream sources unmodified. Record any narrow tensor-runtime
bridge separately, with an Idriç type/FFI attempt and a concrete boundary before
a fallback.

Acquire only named checkpoints in a distinct staging step, record source URL,
terms, archive and extracted-file digests, architecture/config pairing and bytes.
Do not turn a model card size into an acquired-byte receipt. Run actual inference
with network denied after staging; local paths alone do not prove offline operation.
PaddleX import-time host probes and optional font acquisition need explicit treatment.
Preserve the supplied virtual-environment launcher and record actual device
selection rather than trusting a configuration field alone.

Receipts bind parent/submodule/adapter/compiler revisions, actual executable and
Chez payload/support hashes, runtime closure, checkpoint/config/alphabet identities,
decoder/orientation/color handling, exposure/region identities, transform and
sampling-validity identities, parameters, seed/device/dtype, exact arguments, stage exits,
logs, durations and peak memory. Keep network-isolation evidence distinct.

Keep historical receipts immutable. Add statuses separately for SOURCE_VERIFIED,
WEIGHT_VERIFIED, RUNTIME_READY, CHECKPOINT_LOADED, INFERENCE_EXECUTED,
OUTPUT_DECODABLE, TEXT_SCORED, GEOMETRY_REVIEWED and CONNECTIVITY_SCORED.
A stage can be FAILED, BLOCKED, NOT_RUN or UNRESOLVED without later rows becoming PASS.

## Pilot decision rule

On calibration, freeze the abstention operating point and the limited candidate
chains. On sealed groups, a method is a useful aid only in the observed strata
if it adds supported exact recovery over U without new observed critical wrong
assertions, assertions in independently MISSING evidence, false marks or false
connections at that operating point. Report
gains, losses, coverage and the actual error counts. A violation disqualifies
automatic confirmation for that tested purpose while preserving diagnostic output.

Text and connectivity have independent qualification. All-abstain and unavailable
arms cannot win. Zero observed errors in this small pilot does not establish a
zero error probability, broad electrical fidelity or physical-machine acceptance.

The next work is specified in assignments.md; file changes are listed in changes.tsv.
Implementation and private experiment execution require approval of this proposal.
