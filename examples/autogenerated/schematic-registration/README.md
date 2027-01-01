# Synthetic schematic multi-photograph registration: proposed experiment

**Synthetic experiment.** The pull request checks compilation only. Fitting and evaluation remain manual. The numerical expectations below require a separate execution receipt. This follows `paper-contrast-training` in draft PR #7, using the same Idriç compiler revision, Chez backend, Ubuntu 24.04 CPU runner, artifact strategy, and 64/16 split. It is a separate route for photographs of printed schematic pages, not PR #1's scrolled-HMI problem. The private original CPS camera files are not imported or published.

## What is fitted?

A single view has an unknown integer projective pose `Pose {shift_x, shift_y, turn, perspective}`. In page coordinates centered on (16,16), call the centered position `(x,y)`. The predicted sensor position, centered on (20,20), is the rounded version of

```
                    [ 256 (x + shift_x) - turn y ]
(u, v) = -------------------------------------------------,
                         256 + perspective y

                    [ turn x + 256 (y + shift_y) ]
         -------------------------------------------------.
                         256 + perspective y
```

This is a constrained 2-D homography. It includes translation, approximate in-plane rotation (the `turn` coefficient), and one axis of projective foreshortening. It does **not** model independent x/y scale, arbitrary four-corner homographies, lens distortion, rolling shutter, local page curl, or larger rotations. `shift_x` and `shift_y` range from -2 to 2, `turn` is -24/0/24 (roughly -5.4/0/5.4 degrees), and `perspective` is -3/0/3. The 225-element candidate space is searched exhaustively. Projective division and reverse projection use signed, nearest-integer rounding; there is no floating-point fitting.

A camera pixel has an observed brightness and **three-state quality** (`Visibility = Cropped | Usable | Saturated`): cropped/missing (no sample), valid, or saturated/clipped (no ink evidence). An independent uncertain intensity band also abstains. After recording images, the estimator receives only `Frame`, a brightness raster; it never receives `SyntheticView.hidden_pose`, clean diagram labels, mask truth, or exact source coordinates. This is enforced by the `fit_pose : Frame -> Maybe Pose` interface. (The generator and scoring code remain in the same small executable for this first experiment; they must be isolated into separately compiled modules before working on real evidence.)

A simple observation equation is `brightness = clip(illumination - ink_darkening + noise + blur, 0, 255)` for valid pixels, with clipping replacing measurements by 255 and cropping replacing them by absence. A sample at most 140 is ink, at least 166 and below 255 is clear, and the interval between abstains. These thresholds are fixed; the uncertainty is a missing/uncertain classification, not a calibrated posterior probability.

The fixed printed calibration cross at each of three noncollinear positions is searched in sensor space. For a candidate pose `h`:

```
R(h) = 20 * #{usable calibration pixels with mismatched ink/blank}
     -      #{usable calibration pixels}
     +      |shift_x| + |shift_y| + |turn|/24 + |perspective|/3.
```

The pose with the lowest cost is provisionally chosen; ties favor enumeration order. Require at least 85 usable calibration observations and eight ink hits, and mismatches no more than 25% of usable. A **fourth cross** at (26,26), excluded from fitting, must independently match: at least 25 usable samples, three ink hits, and mismatch fraction no greater than one-third. These are fixed experimental gates, not globally learned coefficients. The finite image-specific search is the fitting method. The held-out set measures its behavior on independent underlying generated drawings. It would be inaccurate to call it end-to-end learned real-photo registration.

## What can be joined?

Each synthetic drawing additionally has a 12-cell printed identity code. This is not the integer sheet ID passed to the fitting function. The code is measured separately in both registered sensor images. Eight or more comparable cells must agree exactly; otherwise the **entire page join is refused**. This tests a deliberate negative case (photographs of different printed sheets). Real CPS images do not contain these artificial calibration codes; replacing them with admitted title-block identifiers and distinct printed landmarks is a separate project acceptance requirement. No positive synthetic result certifies that replacement.

For admitted same-page views, each output page pixel samples both registered camera addresses. Saturated, cropped, and ambiguous samples abstain. Two conflicting definite classifications yield `Unresolved`. One definite source is sufficient; if both agree, the first is selected. An output claiming ink or clear paper records `(camera_index, sensor_x, sensor_y)` in `FromPixel`. There is no filling from neighboring strokes or inferred electric connectivity. The source map can be replayed against the recorded camera raster, true synthetic mask, and independently generated camera-to-page mapping, allowing at most one page-pixel rounding error on each axis.

## Generator and preserved evidence

- 80 independent underlying 32×32 synthetic page patterns, two 40×40 camera observations per sheet, 64 training/16 held-out by `sheet mod 5 == 0` (the same split convention as PR #7).
- Variable line, gap and contact geometry and a thin central mark at page (18,19). Four calibration crosses are known printed fixtures; 12 small code cells carry a synthetic page identifier.
- Known shifts, in-plane rotation, one-dimensional perspective, partial crop, clipped flash disks, softening of camera-zero strokes, a side shadow, and deterministic brightness noise. The two exposures have different defects.
- `SyntheticView` retains the true pose, per-pixel mask (0=missing, 1=valid, 2=clipped), and exact source page coordinate for each camera pixel. Receipts contain 160 transform rows and 256,000 camera pixel rows with brightness, mask and source coordinates. The 16 held-out sheets additionally retain 4,080 fused output source-map rows and 16 sheet delimiters.
- The integer formulas are deterministic and require no external photographs, random-number library, GPU, or ML framework. An 80-sheet run has a publicly replayable synthetic seed equivalent: its integer `sheet` and `camera` indices and the exact checked-in equations. This is a small algebraic fixture family, not a realistic distribution of phone photographs.

## Tests and measurements

For **both** unaligned and registered methods, report preserved ink, omitted ink (confidently called blank), invented ink, confidently clear background, unknown/abstained, and correct/incorrect page-source mappings. Weighted error is `3 * missed + invented`, matching PR #7. The unaligned baseline is **identity camera pose for both views**, with the identical pixel classifier and fusion logic; no truth geometry is given to it. Registration error is the sum of absolute sensor-coordinate deviations on five independently chosen page positions per view (ten points per drawing). The independent fourth printed cross is used in the admission gate, not for optimization.

Held-out negative cases, each on 16 diagrams:

1. The camera-zero observation clips the mark at (18,19), but a registered camera-one source must recover it.
2. Both cameras clip the mark; output at that location must remain `Unresolved`.
3. Second view comes from sheet `sheet+1`; identity disagreement must refuse the join.
4. Both frames are completely saturated; fitting must refuse them.
5. Mutate a real mark's recorded source x-coordinate by +4; independent source replay must reject it.

The program exits nonzero if 64/16 legitimate page pairs are not admitted, any negative case fails, a held-out source map is incorrect, registered ink preservation is not better than the unaligned baseline, weighted error does not improve, or held-out mean L1 sample error exceeds one sensor pixel. It does **not** require zero reconstruction errors; these remain explicitly counted. `check-receipts.sh` independently checks row cardinalities, ranges, mask semantics, source coordinate presence and the reported gates. These tests are intentionally stricter than simply displaying a plausible-looking cleaned image.

### Local numerical oracle, not Idriç execution

An equivalent temporary numerical model (used during proposal development; **not** a dependency or part of the proposed repository) was tested across all 80 generated pages including the blur term. It recovered all 160 camera poses exactly on the five audit coordinates, admitted 80/80 matched pairs and refused 80/80 page-swapped pairs. Its held-out mean registration L1 error was 0 sensor pixels, versus 462/160 = 2.8875 pixels for the unaligned baseline. Its held-out confusion counts were:

| 16 held-out pages | Preserved | Missed | Invented | Clear | Unknown | Weighted error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No registration | 100 | 327 | 138 | 2,423 | 1,092 | 1,119 |
| Registration | 816 | 1 | 0 | 3,206 | 57 | 3 |

These are **reference expectations only**. They do not establish that the Idriç code compiles, has identical semantics, performs adequately on a hosted runner, or processes actual photographs correctly. Only a subsequent, user-approved hosted run could establish an Idriç result. The runner retains wall time and peak RSS, so the experiment can also be rejected for excessive cost.

## Reviewing and (later) running

All changes are additive to PR #7 head `48cdb03756f04d2608ddd2d9ef0a7ba9355fbc50`, which is still draft. The new `.github/workflows/train-schematic-registration.yml` is **manual-only** (`workflow_dispatch`); it has no push or pull-request trigger. GitHub normally requires a manually-dispatched workflow to exist on the default branch before its `workflow_dispatch` event can be used. Thus this manual-only workflow is reviewable on the PR branch but may need an approved merge (or an explicitly authorized trigger change) before its hosted run can be dispatched. The workflow reuses PR #7's exact compiler pin `2bce7677f513d711875e978bd6f5ad28b9e54d58` and pinned actions, builds `SchematicRegistration.idric`, runs the test gates, retains 14-day receipts and checksums, and publishes synthetic-only metrics to the job summary. It does not touch private camera images or real-photo acceptance.

Not attempted in this proposal: general page-corner detection, image-based discovery of natural printed landmarks, arbitrary homography or local curl, multi-scale optimization, real CPS image admission, or OCR-based identities. Those are explicit future acceptance gates rather than implied successes of the toy test.
