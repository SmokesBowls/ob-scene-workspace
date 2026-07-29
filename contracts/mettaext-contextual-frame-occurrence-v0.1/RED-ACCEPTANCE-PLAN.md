# Ticket 3 RED Acceptance Plan

Status: plan only; test and implementation files are not authorized by this document
Parent contract: `mettaext-contextual-frame-occurrence-v0.1`
Architecture checkpoint SHA-256: `bde0cd03c67ec7440fa99986dba186f9b53841f8e25c3de62c462708a1642bb5`

## 1. Goal

Define the fail-closed acceptance suite that must be written and observed RED before any T3 implementation exists.

This plan tests one frozen law:

```text
one T1 witness + one sealed context → one isolated evaluation
T2 audit metadata attaches after capture
T4 is the first cross-occurrence comparison layer
```

No test in this plan may generate real semantic proposals, call a model, mutate T1/T2, inspect all occurrences semantically, invoke AP/Godot/runtime, or create projection artifacts.

## 2. Future exact implementation paths

A later implementation ticket must explicitly authorize paths before use. The intended narrow set is:

```text
config/t3/trusted_t3_upstream.lock.json
schemas/context-window/<separately-authorized-context-files>
tools/t3/build_t3_contextual_frame_occurrence.py
tools/t3/validate_t3_contextual_frame_occurrence.py
tests/t3/test_t3_contextual_frame_occurrence.py
fixtures/t3/<explicit-positive-and-toxic-fixture-paths>
candidates/t3/scene_01.contextual-frame-occurrence.v0.1.json
evidence/mettaext-contextual-frame-occurrence-v0.1/ticket-3.validation-receipt.v0.1.json
```

These are reserved design targets, not current mutation authorization. The later ticket must replace placeholders with exact file paths and prohibit all other writes.

## 3. RED entry gate

Before implementation, create only the separately authorized test file and minimal static fixtures. The first collection must include every pinned node ID named by the final reviewed plan.

Future isolated command:

```text
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -I -B -m pytest \
  -p no:cacheprovider \
  tests/t3/test_t3_contextual_frame_occurrence.py -q
```

Required initial result:

```text
RED because the T3 builder, validator, trust lock, context authority,
and operational artifacts do not exist.
```

A missing context authority must remain a failing admission test even after other scaffolding appears.

## 4. Test construction rules

- Derive repository root from the test file’s trusted location, not cwd.
- Disable plugin autoload and Python environment injection.
- Use strict JSON loaders rejecting duplicate keys and non-finite values.
- Reject bool where an integer is required.
- Cap input bytes, collection sizes, string sizes, and nesting depth before schema traversal.
- Hash and parse each artifact from the same immutable bytes.
- Do not import builder code into the independent validator tests.
- Do not share identity/canonicalization helpers between builder and validator.
- Use synthetic one-witness fixtures for local toxics; use the sealed 80-witness fixture only for structural coverage replay, never semantic comparison.
- Every discovered defect gets a failing toxic before repair.
- The receipt-dependent tests run only after pre-receipt toxics pass; do not create receipt recursion.

## 5. RED toxic suite

The names below are normative intent. A later test ticket must pin the exact collected node IDs and hash that ordered list.

### A. Contract and trust-anchor admission

```text
test_t3_paths_begin_red
test_progress_checkpoint_hash_is_exact
test_repository_root_is_code_location_not_cwd_or_environment
test_missing_t3_trust_lock_rejects
test_lock_rejects_duplicate_keys_nonfinite_bool_and_extra_fields
test_lock_rejects_cli_environment_cwd_and_receipt_redirection
test_lock_rejects_absolute_traversal_and_symlink_escape
test_t1_fixture_and_receipt_hashes_are_independently_pinned
test_t2_fixture_and_receipt_hashes_are_independently_pinned
test_coordinated_receipt_hash_substitution_rejects
test_altered_upstream_artifact_rejects
test_t2_postclosure_replay_limitation_does_not_trigger_t2_mutation
```

Expected RED: no T3 trust lock or validator exists.

### B. Context-window prerequisite

```text
test_missing_context_contract_is_input_rejected
test_missing_context_policy_is_input_rejected
test_missing_context_fixture_is_input_rejected
test_missing_context_receipt_is_input_rejected
test_context_receipt_raw_and_content_hashes_are_both_pinned
test_context_policy_identity_and_hash_must_match
test_context_bytes_replay_from_sealed_source
test_context_bounds_reject_empty_reversed_out_of_range_and_utf8_split
test_context_anchor_must_be_fully_contained_once_at_exact_relative_offsets
test_context_byte_and_character_coordinates_must_agree
test_context_copied_text_cannot_authorize_its_own_hash
test_whole_source_is_not_an_implicit_context_default
test_missing_context_cannot_be_semantic_abstention
```

Expected RED: no sealed context-window authority exists. This is an intentional blocker, not a defect to bypass.

### C. Producer invocation isolation and semantic-input-payload capture

```text
test_request_contains_exactly_one_witness_and_one_context
test_captured_semantic_input_payload_bytes_equal_canonical_per_witness_input_bytes
test_semantic_input_payload_is_not_claimed_as_complete_producer_request
test_request_schema_rejects_t2_surface_id
test_request_schema_rejects_t2_group_id_and_candidate_id
test_request_rejects_group_counts_coverage_indexes_and_other_evaluations
test_request_rejects_prior_evaluation_transcript_and_semantic_cache
test_orchestrator_rejects_multiwitness_batch
test_one_clean_invocation_is_required_per_witness
test_producer_cannot_override_trust_paths_or_output_paths
```

Expected RED: orchestrator/request validator does not exist.

`test_semantic_input_payload_is_not_claimed_as_complete_producer_request` proves that a captured `semantic_input_payload` equal to the canonical per-witness input bytes is not, by itself, treated as evidence that the complete producer request (provider envelope, system/developer prompt, invocation configuration) was preserved; `prompt_sha256`/`profile_sha256` remain non-authoritative provenance hashes, not a byte capture.

### D. Exact capture boundary

```text
test_capture_binds_input_semantic_input_payload_and_raw_response_bytes
test_capture_base64_decodes_to_recorded_byte_count_and_sha256
test_capture_preserves_empty_invalid_utf8_bom_and_malformed_bytes_as_evidence
test_duplicate_json_keys_and_nonfinite_values_are_proposal_rejected
test_pathological_depth_and_oversized_response_reject_before_schema_walk
test_capture_id_recomputes_from_domain_input_and_raw_hashes
test_capture_id_does_not_bind_provider_model_prompt_or_profile_identity
test_model_repeatability_is_not_an_acceptance_obligation
test_same_sealed_input_and_same_captured_bytes_rebuild_byte_identically
```

Expected RED: capture and deterministic replay code does not exist.

### E. Semantic terminal-state separation

```text
test_proposed_requires_one_or_more_children_and_no_abstention_reason
test_abstained_requires_zero_children_and_one_allowed_reason
test_unknown_abstention_reason_rejects
test_input_rejected_is_not_a_semantic_result
test_proposal_rejected_is_not_a_semantic_result
test_malformed_is_not_a_semantic_result
test_one_malformed_child_rejects_the_complete_capture
test_builder_must_not_silently_drop_a_child
test_evaluation_proposal_refs_and_proposal_hashes_key_sets_must_match
test_evaluation_proposal_hash_must_match_canonical_proposal_bytes
```

Expected RED: parser/evaluation builder does not exist.

`test_evaluation_proposal_refs_and_proposal_hashes_key_sets_must_match` and `test_evaluation_proposal_hash_must_match_canonical_proposal_bytes` prove the evaluation-envelope rule stated in README §10: JSON Schema cannot express that an array (`proposal_refs`) and an object's key set (`proposal_hashes`) must be identical, nor that each hash value matches the canonical bytes of the record it names. Both are validator-level obligations with no schema-level substitute.

### F. Proposal evidence and authority

```text
test_proposal_has_exactly_one_anchor_witness
test_proposal_anchor_hash_recomputes_from_complete_t1_witness_object
test_proposal_context_binding_recomputes
test_exactly_one_anchor_citation_replays_the_t1_occurrence
test_context_support_citations_stay_inside_the_same_window
test_anchor_and_context_support_cannot_be_substituted
test_generated_symbols_are_not_source_exact_evidence
test_role_binding_allows_only_anchor_context_span_or_unbound
test_role_binding_citation_cardinality_is_fail_closed
test_producer_citation_and_role_indexes_are_unique_contiguous_and_positional
test_role_citation_ids_resolve_only_inside_the_same_proposal
test_dangling_cross_proposal_repeated_and_out_of_range_citation_refs_reject
test_nonzero_float_string_negative_and_bool_confidence_reject
test_zero_valued_float_confidence_literal_rejects_via_raw_token_check
test_authority_must_equal_none
test_promotion_state_must_equal_proposal_only
test_accepted_frame_versions_and_grounded_entity_ids_reject
test_truth_canon_presence_acceptance_promotion_runtime_spawn_render_dispatch_osp_ap_godot_claims_reject_recursively
test_t4_t5_t6_readiness_or_acceptance_claims_reject
test_free_chain_of_thought_hidden_prompt_and_uncited_quote_fields_reject
test_arbitrary_extra_nested_fields_reject
```

Expected RED: proposal validator does not exist.

`test_zero_valued_float_confidence_literal_rejects_via_raw_token_check` proves the case that `confidence_basis_points: {"const": 0}` cannot reject by itself: JSON Schema numeric comparison treats the float literal `0.0` as equal to the integer `0`, so a captured response containing the raw token `0.0` (or `0e0`) must be rejected by inspecting the raw JSON token before/alongside schema validation, not by relying on the parsed numeric value.

### G. T2 audit-only attachment

```text
test_t2_group_id_equals_existing_candidate_id
test_t2_surface_id_recomputes_from_domain_tag_and_exact_unnormalized_surface
test_t2_group_must_cite_anchor_exactly_once
test_t1_and_t2_surface_bytes_must_match
test_unpinned_structurally_valid_t2_fixture_rejects
test_t2_attachment_stage_is_after_capture
test_t2_semantic_input_is_false
test_t2_audit_binding_hash_recomputes
test_t2_metadata_changes_evaluation_hash_but_not_proposal_id
test_t2_group_order_cannot_control_evaluation_order
test_no_t2_metadata_reaches_input_or_capture_semantic_input_payload_bytes
```

Expected RED: deterministic audit attachment does not exist.

### H. IDs, collisions, ordering, and canonical bytes

```text
test_input_id_recomputes_without_self_field
test_context_id_recomputes_from_policy_source_bounds_and_hash
test_proposal_id_recomputes_without_self_field
test_evaluation_id_recomputes_without_self_field
test_no_child_backreference_creates_evaluation_id_cycle
test_proposal_id_excludes_t2_audit_metadata
test_proposal_id_changes_with_anchor_context_capture_item_index_or_semantic_body
test_timestamps_duration_random_ids_paths_and_model_ids_do_not_affect_semantic_ids
test_full_sha256_ids_are_required
test_distinct_preimages_with_same_digest_reject_complete_artifact
test_evaluations_order_by_t1_source_order_not_t2_group
test_proposals_preserve_producer_item_index
test_duplicate_looking_children_in_one_capture_are_not_deduplicated
test_identical_shapes_across_witnesses_remain_separate_records
test_citations_and_role_bindings_follow_contract_order
test_unicode_is_not_normalized_and_apostrophe_variants_remain_distinct
test_canonical_json_uses_sorted_keys_compact_utf8_no_bom_one_lf
test_hash_and_parse_use_same_immutable_bytes
test_repeated_build_from_same_inputs_and_capture_bytes_is_byte_identical
```

Expected RED: independent ID/canonicalization implementations do not exist.

### I. Evaluation cardinality and complete coverage

```text
test_one_admitted_witness_yields_exactly_one_evaluation
test_aggregate_fragment_validates_every_child_under_standalone_schema
test_aggregate_id_arrays_counts_hash_maps_and_ownership_sets_match_children
test_aggregate_witness_map_uses_exact_pinned_80_witness_key_set
test_one_evaluation_cannot_anchor_multiple_witnesses
test_proposal_record_belongs_to_exactly_one_evaluation
test_orphan_proposal_rejects
test_duplicate_evaluation_or_proposal_id_rejects
test_coverage_ledger_has_exactly_80_entries_in_t1_source_order
test_every_t1_witness_appears_exactly_once
test_omitted_duplicated_fabricated_or_reordered_witness_rejects
test_pass_requires_80_validated_zero_input_rejected_zero_proposal_rejected
test_fail_receipt_preserves_rejections_without_semantic_results
test_28_t2_groups_index_all_80_evaluations_only_after_production
```

Expected RED: complete coverage builder/validator does not exist.

### J. Receipt non-self-attestation

```text
test_receipt_issuer_loads_and_validates_fixed_artifacts_itself
test_receipt_rejects_caller_supplied_test_counts_and_acceptance_booleans
test_pass_receipt_rejects_failed_toxics_nonzero_subprocesses_and_forbidden_findings
test_pass_receipt_requires_exact_operational_write_targets
test_receipt_ordered_unique_evaluation_ids_match_valid_ledger_rows
test_receipt_hash_recomputes_excluding_receipt_hash
test_receipt_pins_exact_collected_node_id_list_and_test_file_hash
test_receipt_requires_zero_security_and_logic_findings
test_pass_receipt_requires_context_authority_validated
test_receipt_records_exact_authorized_write_targets
test_receipt_replays_written_artifact_before_closure
```

Expected RED: receipt issuer does not exist.

### K. Forbidden activity and preservation

```text
test_builder_and_validator_do_not_import_each_other
test_no_import_or_call_to_pass3_pass4_pass5_world_rules_or_legacy_semantic_routes
test_no_ap_godot_runtime_canon_osp_projection_or_dispatch_activity
test_no_network_activity_except_separately_declared_producer_boundary
test_no_cross_occurrence_comparison_grouping_aliasing_or_identity_merge
test_exact_output_path_allowlist_rejects_all_other_repository_writes
test_atomic_writer_rejects_symlink_traversal_and_destination_substitution
test_t1_t2_and_component_repository_hashes_remain_unchanged
test_no_broad_git_add_clean_delete_move_or_quarantine
test_protected_workspace_fingerprint_is_unchanged_around_isolated_toxics
```

Expected RED: implementation boundary proofs do not exist.

## 6. RED-to-GREEN staging order

A later implementation must not make the entire suite green in one change. Use these gates:

```text
Gate 0: separately seal context-window authority
Gate 1: trust-lock and strict loaders
Gate 2: per-witness input admission and isolation
Gate 3: exact capture only
Gate 4: proposal/evaluation structural validation
Gate 5: deterministic IDs and canonical bytes
Gate 6: post-capture T2 audit attachment
Gate 7: complete 80-witness coverage replay
Gate 8: receipt issuance and forbidden-activity proof
Gate 9: independent review and closure rerun
```

Each gate requires:

1. observe its toxics RED;
2. implement only the minimum authorized slice;
3. observe that gate GREEN;
4. rerun all prior gates;
5. verify exact path mutations;
6. stop for review before the next authority boundary.

No gate may invoke a real semantic model until the context authority, request isolation, capture sink, and exact producer profile have separate approval.

## 7. Acceptance stop rule

T3 cannot close unless all of the following are observed:

```text
context prerequisite independently PASS
all pinned T3 toxics PASS
80/80 admitted witnesses have exactly one valid evaluation
0 input_rejected
0 proposal_rejected
all IDs and citations independently replay
canonical rebuild from captured bytes is byte-identical
T2 metadata absent from producer input/semantic-input-payload bytes
no occurrence comparison before T4
no forbidden activity
T1/T2/component repositories unchanged
independent review PASS with zero findings
```

A model’s plausible output, repeated generation, schema success alone, or a self-issued receipt cannot close T3.
