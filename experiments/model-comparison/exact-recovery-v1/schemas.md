# Proposed private records and public synthetic examples

Status: PROPOSED schema contract. No real annotation records are included.
First-party parsing, validation and scoring belong to Idriç. Grease coordinates
existing programs. Use plain files and TSV; upstream-required JSON may be retained
verbatim as an external interface artifact and normalized into these records.

## Ownership

The inference runner receives images, target regions, geometry inputs and frozen
configuration. It does not receive reference transcriptions or reference graphs.
Predictions are finalized and hashed before an evaluator admits sealed references.
The scorer must not call the image-processing implementation to derive expected
answers. Reference and candidate readers are distinct roles with recorded provenance.

All populated records below are private. Public fixtures use newly invented
synthetic strings and drawings. Do not copy a private label, crop, layout or result
into a synthetic fixture merely by redrawing it.

## Files and required fields

| Record | Required fields |
| --- | --- |
| exposures.tsv | exposure_id, source_file, source_sha256, source_bytes, decoded_file, decoded_sha256, decoder_identity, width, height, orientation, group_id, capture_event_id, timing_evidence, display_state_status |
| groups.tsv | group_id, domain, page_or_device_identity, revision_or_template, session_scope, split, generalization_stratum, allocation_basis |
| regions.tsv | region_id, exposure_id, native_bounds_or_polygon, field_kind, static_or_dynamic, target_selection_basis, declared_context, geometry_eligibility |
| references.tsv | reference_id, region_id, literal_text_file_or_graph_file, truth_status, independent_source, revision_match, reviewer_ids, adjudication_basis, same_event_evidence_for_dynamic |
| exposure-support.tsv | exposure_support_id, exposure_id, region_id, source_span_or_corridor, exposure_support_state, observed_cause, evidence_record, independent_reviewer |
| characters.tsv | reference_id, symbol_index_if_known, source_polygon_if_known, symbol_or_alternatives_file, truth_status, exposure_support_id |
| absent-marks.tsv | site_id, exposure_id, region_id, source_bounds, absent_mark_kind, independent_absence_evidence, exposure_support_id |
| graph-reference.tsv | graph_id, exposure_id, region_id, ports_file, traces_file, nodes_file, positive_pairs_file, negative_pairs_file, unknowns_file, convention_version |
| transforms.tsv | transform_id, exposure_id, input_shape, output_shape, fitting_landmarks_file, withheld_landmarks_file, mapping_file, mapping_direction, coordinate_convention, interpolation, quantization, sampling_footprint_file, sampling_validity_mask_file, sampling_validity_status |
| predictions.tsv | prediction_id, run_id, candidate_id, exposure_id, region_id, source_span_if_available, decision_status, literal_output_file, alternatives_file, alignment_status, raw_ocr_record, policy_digest |
| graph-predictions.tsv | prediction_id, run_id, candidate_id, exposure_id, region_id, local_assertion_id, claimed_relation, path_or_separation_evidence, extraction_or_reader_identity |
| candidates.tsv | candidate_id, parent_head, source_pins_file, checkpoint_receipt, config_digest, ordered_stages, context_policy, output_density, OCR_identity, decision_policy_digest, eligibility |
| run.tsv | run_id, candidate_id, exposure_id, stage, stage_status, exact_argv_file, environment_receipt, input_hashes, output_hashes, stderr_file, exit_code, timing, memory, original_after_hash, network_receipt |
| scores.tsv | experiment_id, scorer_identity, reference_digest, prediction_digest, group_id, stratum, metric, numerator, denominator, exclusions, result_status |
| retakes.tsv | request_id, exposure_id, region_id, evidence_reason, original_crop_reference, specific_next_view, dynamic_new_observation_notice, disposition |
| freeze.tsv | experiment_id, protocol_digest, split_digest, reference_digest, support_digest, region_digest, candidate_digest, policy_digest, geometry_tolerance_digest, scorer_digest, frozen_at |
| qualification.tsv | subject, stage, status, evidence_boundary, receipt_reference, observed_limit |

Literal text belongs in separate UTF-8 files so tabs/newlines cannot silently
change TSV structure. A frozen transcription policy defines meaningful line breaks,
spaces and symbol inventory. Parser bounds, duplicate identities, control characters,
paths, missing companion files and digest mismatches require explicit rejection.

The file names above define logical records. Earth may combine small records only
if it preserves ownership, typed states, all fields and the reviewable contract.
A change in semantics returns to the design owner.

## Typed distinctions

Reference truth: KNOWN, PARTIAL, UNRESOLVED.
Exposure support: SUPPORTED, AMBIGUOUS, MISSING, UNASSESSED.
Predicted decision: ASSERTED, ABSTAINED_CHARACTER, ABSTAINED_SPAN,
FIELD_NOT_DETECTED, EXECUTION_FAILED.
Graph relationship: CONNECTED, DISCONNECTED, UNKNOWN.
Stage: SOURCE, CHECKPOINT, RUNTIME, LOAD, INFERENCE, DECODE, GEOMETRY,
TEXT_SCORE, TOPOLOGY_SCORE.
Stage outcome: NOT_RUN, BLOCKED, FAILED, EXECUTED_UNREVIEWED,
REVIEWED_PARTIAL, QUALIFIED_FOR_DECLARED_SCOPE.
Privacy: PRIVATE_REAL or PUBLIC_SYNTHETIC.

A raw OCR probability is stored as diagnostic data with its engine/level, never
converted into a truth status. A word score cannot become multiple character scores.
Unknown reference, output abstention, missing detection and execution failure are
different states. Empty text is not an unknown span. A literal question mark is text.

Predicted unknown spans retain location and unknown length when appropriate; the
schema must not reveal reference character counts to the candidate. Evaluation
alignment is deterministic and frozen independently. Insertions, omissions and
explicit abstentions remain distinct result counts.

## Geometry and graph admission

Every raster, mapping, support mask, trace and prediction carries its exposure
identity. Reject a plausible coordinate map from another photograph. A graph
requires declared terminals/ports and drawing conventions; no components are
bridged merely because their rendered pixels touch.

For bilinear/dewarped outputs, sampling_footprint describes contributing source
coordinates and interpolation; sampling_validity records geometric bounds and
mapping validity. exposure_support separately records whether distinguishing
visible evidence exists. Valid sampling cannot upgrade exposure_support; both
requirements must hold for source-supported qualification. For exact nearest sampling, selected-pixel replay may be checked.
For restored outputs, lineage is dependence on an original, not observed-pixel
identity. Invalid, folded or out-of-frame regions cannot establish blankness,
correct disconnection or source-supported text.

False-mark rates count eligible preannotated negative sites with at least one
false mark of the specified kind, once per site. Whole-field discoveries outside
those sites use separate counts and audited-field denominators. False-connection
rates count each predefined negative pair once; duplicate assertions are separate.

A local negative pair requires independently witnessed separation within its
window. A whole-net disconnected claim additionally needs adequate coverage to
exclude alternate paths. Unknown portions cannot become negative evidence.

## Minimal semantic regression requirements

- Exact synthetic minus, decimal, colon, slash, leading zero and suffix changes.
- Wrong digit that retains all selected contrast-probe pairs.
- Literal question mark versus abstention; zero/one/many-character unknown spans.
- Wrong source, stale split digest and wrong dynamic exposure rejected.
- False added symbol, omitted symbol and explicit abstention scored differently.
- All-abstain, all-unknown-reference and empty witness sets cannot grant success.
- Partial truth cannot become complete exact-field recovery.
- Failure and unavailable models remain visible without fabricated accuracy.
- Known-negative marks, blank regions and random identifiers retain denominators.
- Candidate text/policy process cannot read sealed references.
- Fitting landmarks cannot be reused as withheld geometry witnesses.
- Warp padding cannot count as observed blank background.
- Disconnected crossing, junction, open contact gap, parallel traces and a hidden
  path distinguish connected/disconnected/unknown.
- Conductor edit outside the old probes is detected by the separate topology test.
- Public fixture export rejects PRIVATE_REAL provenance and private paths.

Tests use hand-specified expected counts and graphs. Include tests whose candidate
is intentionally wrong while the historical point witnesses pass. A test that
recomputes expected answers through the candidate implementation is insufficient.
