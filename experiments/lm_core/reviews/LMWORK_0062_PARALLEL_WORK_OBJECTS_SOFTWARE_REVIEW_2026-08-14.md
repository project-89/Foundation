# LMWORK-0062 parallel work objects software review

Date: 2026-08-14  
Review kind: software  
Verdict: **FATAL**  
Credit: **false**

## Scope and independence

I reviewed only the inactive `LMWORK-0062` implementation and its submitted,
projection-current descendant. I am `fresh-lm-core-software-referee`, the
packet-assigned `built_rig_referee`, in a fresh Foundation session. I am
distinct from `codex-sol`, which built, documented, submitted, and settled the
candidate, and from any future adjudicator or integrator. I changed no source,
schema, fixture, registry semantics, generated view, candidate byte, packet,
policy, or MCP server and performed no adjudication, activation, projection
settlement, broad CI, build, GenViews run, science, promotion, or credit action.

This review binds the exact frozen source candidate
`3f96443e824f718bfedb0db8f915288937aeecfc` / tree
`4f4012180dfd460756f5d1c0b3bea0be1c04bed9`, the exact submitted review base
`18ea12d214e401fd84c157b1853ae590d300d0d3` / tree
`1b91d96cb698a6671c5ba6cd8ab63a4341b89936`, and submission event
`20260814T180525Z-LM-CORE-RIG-decision-47cbb723bb9c` (content SHA-256
`47cbb723bb9ccee09ee3505dfeb068b5d7ff8a0c9e82cec475cea60e563b0c8f`).
Activation was absent and Foundation sessions were empty before referee
custody.

## Exact candidate and mutation-locality inspection

The candidate is a sole-parent child of
`0bc68e7b08affd90801dba8cd30ff0e2ecf295e4` and changes 21 paths: the new
`work_objects.py`; additive v2 scheduling in `work_slots.py`; eight closed
schemas plus the inert cutover descriptor; seven fixtures; one focused test
module; and bounded `foundationctl`/README changes. It adds 8,700 lines and
deletes one line. `experiments/lm_core/command_center/mcp_server.py` is
byte-unchanged (18,536 bytes, SHA-256
`6e3d71038dee3396b0c7c0f075db2f18b8963bd266e16ff0f60cb4e48303fc3d`).
No activation certificate exists.

The implementation contains useful locality mechanisms: a digest-derived
singular object path; no-follow directory traversal; same-directory private
temporary creation; atomic no-replace link; `fsync`; `nlink == 1`; exact-byte
reopen; affected-work/dependency loading; and separation of message/activity
overlays from stage derivation. Those mechanisms do not satisfy the registered
mutation-census requirement by themselves.

## FATAL findings

### F1 — required mutation census is absent (I7, P0)

The registered handoff requires `mutation_census_v1` for each legal and
adversarial operation, recording before/after path, type, mode, blob, SHA-256,
bytes, and untracked census, and proving that only the new content-addressed
path changes while legacy/generated roots remain byte-identical. The exact
candidate contains no `mutation_census_v1`, no equivalent before/after census
record, and no test that invokes a real `foundationctl` publication and checks
the complete repository path delta. A repository-wide search across
`work_objects.py`, `foundationctl`, schemas, and `test_work_objects.py` returns
no census mechanism. The no-replace unit test checks filesystem attack cases
inside temporary directories, but it does not prove the required mutation
locality of a legal or hostile command. This directly triggers the registered
stop condition: an ordinary publication “lacks an exact mutation census.”

### F2 — named disconnected-branch regression does not exercise Git convergence (I7/I4, P0)

The registered regression requires constructing a disjoint branch rooted at
the exact 0057 candidate, placing 0060 state on the other branch, merging both
ancestries, discovering both shards from Git, and proving equal projections in
either merge order without a global lease or rewritten custody bytes. The
test bearing the mandated name,
`test_v2_0060_before_0057_unknown_foreign_claim_is_disjoint_not_global_corruption`,
does not create a Git repository, branch, commit, merge, or object-store shard.
It constructs two in-memory WorkSpec dictionaries, projects them in reversed
list order, and checks an unknown in-memory activity diagnostic. Therefore it
does not test `validate_introductions`, branch ancestry, ordinary Git merge,
byte preservation, discovery after merge, or the no-global-mutation claim.
Static code inspection shows plausible content-addressed convergence logic,
but the exact hostile control promised by the P0 work record is missing. This
triggers the stop condition that disjoint branches must converge without
rewriting custody objects and the explicit named-regression requirement.

These are release-blocking qualification gaps, not requests to reopen the
architecture. The bounded repair is to add the already-specified census
observer and make the existing named regression exercise real temporary Git
branches/merges. This review does not implement that repair.

## Exact focused-test-to-invariant ledger

Each retained test below maps to exactly one invariant from the coordinator
plan. A mapping is not a claim that the test fully proves the invariant.

### `test_work_objects.py` — 27 tests

| Test | Invariant |
|---|---|
| `test_v2_cli_routes_are_inert_before_activation` | I6 |
| `test_v2_schedule_reads_one_validated_certificate_and_consults_only_overlap` | I6 |
| `test_terminal_activity_is_diagnostic_not_global_scheduler_failure` | I5 |
| `test_v2_activation_blocks_legacy_registration_recovery_roll_forward` | I6 |
| `test_v2_0060_before_0057_unknown_foreign_claim_is_disjoint_not_global_corruption` | I7 |
| `test_canonical_parser_rejects_duplicate_keys_and_nonfinite_values` | I1 |
| `test_schema_fixtures_and_inert_descriptor_are_closed_and_digest_bound` | I1 |
| `test_publication_is_inactive_by_default_and_no_replace_is_idempotent` | I2 |
| `test_engineering_stage_reaches_decision_pending_only_after_software_pass` | I3 |
| `test_scientific_stage_table_requires_all_gates_receipt_result_and_decision` | I3 |
| `test_candidate_fork_is_forensic_required` | I4 |
| `test_comparable_candidate_revision_has_one_causal_head` | I4 |
| `test_candidate_scope_escape_and_unregistered_scientific_argv_are_forensic` | I7 |
| `test_malformed_or_old_generation_message_never_enters_authority` | I5 |
| `test_messages_are_non_authoritative_and_reply_order_is_causal` | I5 |
| `test_premature_complete_decision_is_forensic_and_late_review_is_repairable` | I4 |
| `test_authority_loader_ignores_hostile_message_directory` | I5 |
| `test_review_execution_and_decision_custody_transplants_fail_locally` | I3 |
| `test_exact_transitive_dependency_binding_is_required` | I3 |
| `test_duplicate_display_id_is_global_projection_forensic` | I1 |
| `test_global_display_scan_fails_closed_on_malformed_work_spec_shard` | I8 |
| `test_dangling_activation_symlink_is_forensic_not_inactive` | I6 |
| `test_activation_absence_is_allowed_only_before_first_git_introduction` | I6 |
| `test_grandfather_snapshot_membership_is_derived_not_caller_released` | I6 |
| `test_no_replace_rejects_symlink_hardlink_escape_and_crash_residue` | I2 |
| `test_activity_expiry_and_unknown_foreign_records_never_poison_authority` | I5 |
| `test_scheduler_is_deterministic_and_grandfather_conflicts_are_local` | I4 |

### `test_work_slots.py` — 18 tests

| Test | Invariant |
|---|---|
| `test_canonical_inventory_exactly_partitions_54_rungs_and_18_adapters` | I1 |
| `test_completed_work_is_linked_without_closing_a_rung_or_adapter` | I3 |
| `test_empty_slots_are_needs_scoping_even_when_prose_and_evidence_say_pass` | I8 |
| `test_architecture_dependencies_are_visible_context_not_hidden_scheduler_edges` | I4 |
| `test_work_must_explicitly_target_each_slot` | I8 |
| `test_live_research_cannot_gain_readiness_from_focus_without_target_slots` | I3 |
| `test_phase3_cardinality_drift_fails_closed` | I8 |
| `test_unknown_work_or_evidence_targets_fail_closed` | I8 |
| `test_projection_is_byte_deterministic` | I4 |
| `test_scheduler_respects_dependencies_conflicts_groups_and_resources` | I4 |
| `test_one_sided_conflict_is_enforced_symmetrically` | I4 |
| `test_only_complete_dependencies_satisfy_the_gate` | I3 |
| `test_paused_successor_exposes_exact_blocked_prerequisite` | I4 |
| `test_global_limit_prevents_launch_without_dispatching` | I8 |
| `test_manual_only_work_is_claimable_but_never_auto_suggested` | I3 |
| `test_manual_only_policy_rejects_unknown_or_unsorted_ids` | I8 |
| `test_scheduler_output_is_deterministic_and_contains_no_work_claim_prose` | I5 |
| `test_invalid_limits_unknown_edges_and_conflicting_active_work_fail_closed` | I8 |

## Read-only validation

- Python compilation: PASS for `foundationctl`, `work_objects.py`,
  `work_slots.py`, and both focused test modules.
- Focused work-object tests: PASS, 27/27 in 1.459 seconds.
- Focused scheduler tests: PASS, 18/18 in 0.063 seconds.
- Candidate and current-tree `git diff --check`: PASS.
- Strict validation: PASS — 30 claims, 19 packets, 1,058 events, 18 organs,
  320 Lean nodes.
- Formal declaration map: CURRENT.
- Generated program/Living Mind views: CURRENT.
- Current branch before report custody: clean; activation absent; sessions
  empty.

No command exceeded 20 minutes. I did not run `ci/check.sh`, either negative
script, a Lean/Lake build, GenViews, a full Foundation suite, or any activation
path.

## Verdict

**FATAL.** The focused corpus is green, and the kernel has substantial
fail-closed machinery, but two explicitly registered P0 controls are not
actually present: exact mutation census and real disconnected-branch Git
convergence. `LMWORK-0062` must not be adjudicated PASS, merged as complete, or
activated from this candidate. Activation remains absent and this verdict
grants no credit.
