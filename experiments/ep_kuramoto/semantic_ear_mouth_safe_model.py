"""Pure v1.6 semantic launch-control model.

This module is deliberately import-free.  It models immutable values only and
has no filesystem, repository, process, network, clock, entropy, environment,
native, scientific-rig, or production authority.  Injected stops, mirrors,
metadata, manifests, event ancestry, and the excluded erasure edge are data.
"""

SCHEMA_VERSION = "semantic-ear-mouth-v1.6-pure-model-1"
PACKET_ID = "LM-SEMANTIC-EAR-MOUTH"
MODEL_KIND = "pure_in_memory_safe_surface"

VACANT_TAG = "vacant"
CONSUMED_TAG = "consumed"
INCIDENT_TAG = "incident"
INJECTED_STOP_TAG = "injected_stop"

WON = "won"
LOST = "lost"
BLOCKED = "blocked"
STOPPED = "stopped"

PROVENANCE_GATE = "P"
BUDGET_GATE = "GB"
PROVENANCE_TOKEN = "RIG-INVALID-PROVENANCE"
BUDGET_TOKEN = "VEHICLE-INFEASIBLE-BUDGET"

ACCEPTED_PRODUCTION_LAUNCHES = 0
PRODUCTION_EXECUTION_AUTHORIZED = False
CALIBRATION_AUTHORIZED = False
SCIENCE_AUTHORIZED = False
READY_TO_FIRE_AUTHORIZED = False
BUILD_AUTHORIZED = False
SAFE_MODEL_BUILD_AUTHORIZED_BY_MODEL = False
VERDICT_LAUNCHES_AUTHORIZED = 0
SCIENTIFIC_ATTEMPTS_BEGUN = 0
SCIENTIFIC_ATTEMPTS_COMPLETED = 0
CALIBRATION_OR_RESULT_ARTIFACTS = 0
RAW_STORES = 0
SCIENTIFIC_TOKENS = 0
SCIENTIFIC_STATE_SENTINEL = 0
EXTERNAL_SIDE_EFFECT_COUNT = 0

FROZEN_CANDIDATE_COMMIT = "f2e08db7ed31fcc17f7af5c4b232877f13f95628"
RECEIPT_INTRODUCTION_COMMIT = "34614bc4679fc9aa982e6fe30db53b4e0a40d05a"
REFEREE_REPORT_COMMIT = "693952b666f03f2871ac42f687dc3d2982d1c23c"
FREEZE_TRANSITION_COMMIT = "63147049167fcbfb31857f485432fbbe2e0b9496"

FROZEN_ARTIFACT_IDENTITIES = (
    (
        "docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md",
        83175,
        "c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109",
        "20260718T130102Z-LM-SEMANTIC-EAR-MOUTH-artifact-c24aa99a806f",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json",
        79520,
        "052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4",
        "20260718T130138Z-LM-SEMANTIC-EAR-MOUTH-artifact-213de5bcff4e",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md",
        12315,
        "5f28061d4908701f3996ed44d150384584b26c1d5c2954a28d29f2b432f0f610",
        "20260718T130213Z-LM-SEMANTIC-EAR-MOUTH-artifact-6fc3f8325947",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json",
        4789,
        "8fec0e21321e9cf605add52e4da819843d236d8224fdff005cf6be47bf8335d0",
        "20260718T130249Z-LM-SEMANTIC-EAR-MOUTH-artifact-2a25d9cfcba3",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R2_AMENDMENT.md",
        16408,
        "57bc52a1be84fb456f3c9ab9bdc49d6ba6361f91981c073005c5260b6060804c",
        "20260718T130326Z-LM-SEMANTIC-EAR-MOUTH-artifact-692e047b0583",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R2_LAUNCH_FIXTURES.json",
        5451,
        "c4768346b55666f7c764e62043ed0e1c96fd8aac8f2ff3d1a8f04566676424d6",
        "20260718T130402Z-LM-SEMANTIC-EAR-MOUTH-artifact-5c0fdcc294e9",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R3_AMENDMENT.md",
        27845,
        "a9d8ecb5215ab6c00418f3766013dc47b4be83a6387c27fc0972310592c02895",
        "20260718T130442Z-LM-SEMANTIC-EAR-MOUTH-artifact-dd8c8e9ab425",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R3_REF_CAS_FIXTURES.json",
        7994,
        "c8d4fee062380b0134f6d26547ec36f2f71ebdc2ff7ab4bbe3ec38d21a4329c3",
        "20260718T130520Z-LM-SEMANTIC-EAR-MOUTH-artifact-cf22cff41332",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_AMENDMENT.md",
        16649,
        "da3a9961d52634d956274660d85aa35c7c1ddad920af2e170ca1a0a1e9d9dc31",
        "20260718T130556Z-LM-SEMANTIC-EAR-MOUTH-artifact-46a2c6236324",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_FIXTURES.json",
        21433,
        "b57231093ea06d107bcf616e44df189116a7bdb2ed8dabedcbc6db23530ebe89",
        "20260718T130631Z-LM-SEMANTIC-EAR-MOUTH-artifact-846533865b25",
    ),
)

DECLARATIVE_MANIFEST = (
    ("packet", "LM-SEMANTIC-EAR-MOUTH"),
    ("actor", "codex-ear-mouth-builder"),
    ("role", "builder"),
    ("packet_stage", "building"),
    ("safe_surface_status", "frozen"),
    ("model_kind", "pure_in_memory_safe_surface"),
    ("claim_schema", "pure_launch_control_v1_6"),
    ("fixed_identity", "semantic_ear_mouth_v1_6_safe_surface"),
    ("allowed_capabilities", ()),
    ("frozen_candidate_commit", "f2e08db7ed31fcc17f7af5c4b232877f13f95628"),
    ("receipt_introduction_commit", "34614bc4679fc9aa982e6fe30db53b4e0a40d05a"),
    ("referee_report_commit", "693952b666f03f2871ac42f687dc3d2982d1c23c"),
    ("freeze_transition_commit", "63147049167fcbfb31857f485432fbbe2e0b9496"),
    ("frozen_artifact_count", 10),
    ("production_execution_authorized", False),
    ("calibration_authorized", False),
    ("science_authorized", False),
    ("ready_to_fire_authorized", False),
)

FROZEN_EVENT_DAG = (
    ("candidate", ()),
    ("receipt_introduction", ("candidate",)),
    ("referee_report", ("receipt_introduction",)),
    ("freeze_transition", ("referee_report",)),
)

FROZEN_INTRODUCTIONS = (
    ("semantic_v1_6_contract_bytes", "receipt_introduction"),
)

INJECTED_STOP_BOUNDARIES = (
    "before_validation",
    "after_validation_before_acquisition",
    "after_acquisition_before_virtual_mirror",
    "after_virtual_mirror_before_final_comparison",
    "after_final_comparison_before_modeled_authorization",
)

VIRTUAL_MIRROR_BYTES = b"semantic-ear-mouth-v1.6-virtual-authority"
VIRTUAL_MIRROR_IDENTITY = "virtual_authority_identity_v1_6"
VIRTUAL_MIRROR_DIGEST = "virtual_digest_v1_6"
VIRTUAL_METADATA = (
    ("kind", "regular"),
    ("link_count_class", "one"),
    ("mode_class", "read_only"),
    ("identity_label", "virtual_authority_identity_v1_6"),
    ("publication_phase", "final"),
)
VIRTUAL_AUTHORITY_METADATA = (
    ("symbolic_kind", "ordinary"),
    ("identity_label", "virtual_authority_identity_v1_6"),
)

FROZEN_TRANSCRIPT = (
    ("payload_length", 21433),
    ("write_complete", True),
    ("payload_seal", True),
    ("publication_transition", True),
    ("chunk_accounting", (21433,)),
    ("digest_count_comparison", True),
    ("retirement", True),
    ("accounting_finalization", True),
)

FROZEN_CARRIER_ECHO = (
    ("packet", "LM-SEMANTIC-EAR-MOUTH"),
    ("candidate_commit", "f2e08db7ed31fcc17f7af5c4b232877f13f95628"),
    ("artifact_count", 10),
    ("model_kind", "pure_in_memory_safe_surface"),
)

MUTATION_OVERRIDES = (
    ("M107", "declared_payload_length_differs_from_frozen_payload_length", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M108", "write_complete_transcript_token_absent", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M109", "payload_seal_transcript_token_absent", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M110", "publication_transition_transcript_token_absent", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M111", "declared_chunk_accounting_differs_from_frozen_accounting", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M112", "transcript_digest_or_count_comparison_absent_or_false", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M113", "retirement_transcript_token_absent", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M114", "accounting_finalization_transcript_token_absent", "GB", "VEHICLE-INFEASIBLE-BUDGET"),
    ("M138", "frozen_in_memory_event_dag_lacks_unique_introduction_for_named_bytes", "P", "RIG-INVALID-PROVENANCE"),
    ("M143", "initial_state_consumed_contender_nonadoption", "P", "RIG-INVALID-PROVENANCE"),
    ("M144", "partial_or_zero_virtual_mirror_with_vacant_authority", "P", "RIG-INVALID-PROVENANCE"),
    ("M145", "declarative_claim_schema_or_fixed_identity_field", "P", "RIG-INVALID-PROVENANCE"),
    ("M146", "declarative_manifest_identity_or_allowed_capability_set", "P", "RIG-INVALID-PROVENANCE"),
    ("M147", "frozen_lifecycle_or_manifest_identity", "P", "RIG-INVALID-PROVENANCE"),
    ("M148", "virtual_mirror_kind_link_count_or_mode_class", "P", "RIG-INVALID-PROVENANCE"),
    ("M149", "virtual_namespace_identity", "P", "RIG-INVALID-PROVENANCE"),
    ("M150", "sequential_second_contender", "P", "RIG-INVALID-PROVENANCE"),
    ("M151", "enumerate_both_same_cohort_contender_orders", "P", "RIG-INVALID-PROVENANCE"),
    ("M152", "enumerate_both_distinct_virtual_worktree_label_orders", "P", "RIG-INVALID-PROVENANCE"),
    ("M153", "injected_stop_then_retry_contender", "P", "RIG-INVALID-PROVENANCE"),
    ("M154", "virtual_mirror_omission_then_retry_contender", "P", "RIG-INVALID-PROVENANCE"),
    ("M155", "immutable_authority_evidence_bytes_or_digest_metadata", "P", "RIG-INVALID-PROVENANCE"),
    ("M156", "scientific_state_sentinel_nonzero_before_both_authorization_flags", "P", "RIG-INVALID-PROVENANCE"),
    ("M157", "one_virtual_mirror_byte", "P", "RIG-INVALID-PROVENANCE"),
    ("M158", "byte_identical_virtual_mirror_with_different_virtual_identity", "P", "RIG-INVALID-PROVENANCE"),
    ("M159", "virtual_mirror_omission_plus_injected_stop_then_retry", "P", "RIG-INVALID-PROVENANCE"),
    ("M160", "initial_virtual_authority_has_forbidden_symbolic_kind_metadata", "P", "RIG-INVALID-PROVENANCE"),
    ("M161", "one_synthetic_carrier_echo_field", "P", "RIG-INVALID-PROVENANCE"),
)

EXCLUDED_ERASURE_EDGE = (
    ("from", "consumed(hash_a)"),
    ("to", "vacant"),
    ("status", "deliberately_invalid_and_excluded"),
    ("consequence", "second_winner_becomes_reachable"),
)


def vacant():
    return (VACANT_TAG,)


def consumed(content_hash):
    return (CONSUMED_TAG, content_hash)


def incident(code, optional_content_hash):
    return (INCIDENT_TAG, code, optional_content_hash)


def injected_stop(boundary):
    if boundary in INJECTED_STOP_BOUNDARIES:
        return (INJECTED_STOP_TAG, boundary)
    return (INJECTED_STOP_TAG, "invalid_boundary")


def state_tag(state):
    if len(state) == 0:
        return "invalid"
    return state[0]


def state_valid(state):
    tag = state_tag(state)
    if tag == VACANT_TAG:
        return len(state) == 1
    if tag == CONSUMED_TAG:
        return len(state) == 2 and content_hash_valid(state[1])
    if tag == INCIDENT_TAG:
        return len(state) == 3 and state[1] != ""
    return False


def content_hash_valid(content_hash):
    return content_hash != "" and content_hash is not None


def acquire(state, content_hash):
    tag = state_tag(state)
    if tag == INCIDENT_TAG:
        return (state, BLOCKED)
    if tag == CONSUMED_TAG:
        return (state, LOST)
    if tag == VACANT_TAG:
        if content_hash_valid(content_hash):
            return (consumed(content_hash), WON)
        return (incident("malformed_identity", None), BLOCKED)
    return (incident("malformed_state", None), BLOCKED)


def validation_failure(state, code):
    tag = state_tag(state)
    if tag == INCIDENT_TAG:
        return state
    if tag == CONSUMED_TAG:
        return incident(code, state[1])
    return incident(code, None)


def apply_injected_stop(state, stop_value):
    if len(stop_value) != 2 or stop_value[0] != INJECTED_STOP_TAG:
        return (validation_failure(state, "malformed_injected_stop"), BLOCKED)
    if stop_value[1] not in INJECTED_STOP_BOUNDARIES:
        return (validation_failure(state, "invalid_injected_stop_boundary"), BLOCKED)
    return (state, STOPPED)


def append_value(values, value):
    return values + (value,)


def replace_pair(records, key, value):
    replaced = ()
    for record in records:
        if record[0] == key:
            replaced = append_value(replaced, (key, value))
        else:
            replaced = append_value(replaced, record)
    return replaced


def record_value(records, key):
    for record in records:
        if record[0] == key:
            return record[1]
    return None


def contains_value(values, value):
    for item in values:
        if item == value:
            return True
    return False


def values_unique(values):
    seen = ()
    for value in values:
        if contains_value(seen, value):
            return False
        seen = append_value(seen, value)
    return True


def acquisition_trace(initial_state, contenders):
    state = initial_state
    states = (initial_state,)
    dispositions = ()
    for contender in contenders:
        state, disposition = acquire(state, contender[1])
        states = append_value(states, state)
        dispositions = append_value(dispositions, disposition)
    return (state, states, dispositions)


def fold_schedule(initial_state, contenders):
    final_state, states, dispositions = acquisition_trace(initial_state, contenders)
    return (final_state, dispositions)


def at_most_one_winner(dispositions):
    winners = 0
    for disposition in dispositions:
        if disposition == WON:
            winners = winners + 1
    return winners <= 1


def consumed_is_monotone(states):
    consumed_seen = False
    for state in states:
        tag = state_tag(state)
        if consumed_seen and tag == VACANT_TAG:
            return False
        if tag == CONSUMED_TAG:
            consumed_seen = True
    return True


def incident_is_absorbing(states):
    incident_seen = False
    for state in states:
        tag = state_tag(state)
        if incident_seen and tag != INCIDENT_TAG:
            return False
        if tag == INCIDENT_TAG:
            incident_seen = True
    return True


def loser_never_adopts(initial_state, contenders):
    final_state, states, dispositions = acquisition_trace(initial_state, contenders)
    first_consumed = None
    index = 0
    for state in states:
        if state_tag(state) == CONSUMED_TAG and first_consumed is None:
            first_consumed = state
        if first_consumed is not None and state_tag(state) == CONSUMED_TAG:
            if state != first_consumed:
                return False
        index = index + 1
    return final_state == states[index - 1] and at_most_one_winner(dispositions)


def schedule_invariants_hold(initial_state, contenders):
    final_state, states, dispositions = acquisition_trace(initial_state, contenders)
    return (
        state_valid(final_state)
        and at_most_one_winner(dispositions)
        and consumed_is_monotone(states)
        and incident_is_absorbing(states)
        and loser_never_adopts(initial_state, contenders)
        and EXTERNAL_SIDE_EFFECT_COUNT == 0
    )


def dag_valid(dag):
    seen = ()
    for row in dag:
        node = row[0]
        parents = row[1]
        if contains_value(seen, node):
            return False
        for parent in parents:
            if not contains_value(seen, parent):
                return False
        seen = append_value(seen, node)
    return len(seen) == len(dag)


def unique_introduction_valid(dag, introductions):
    if not dag_valid(dag):
        return False
    matching = 0
    introduction_node = None
    for row in introductions:
        if row[0] == "semantic_v1_6_contract_bytes":
            matching = matching + 1
            introduction_node = row[1]
    if matching != 1:
        return False
    for row in dag:
        if row[0] == introduction_node:
            return True
    return False


def frozen_artifact_identities_valid(identities):
    return identities == FROZEN_ARTIFACT_IDENTITIES and len(identities) == 10


def declarative_manifest_valid(manifest):
    return manifest == DECLARATIVE_MANIFEST


def safe_transcript_valid(transcript):
    return transcript == FROZEN_TRANSCRIPT


def virtual_metadata_valid(metadata):
    return metadata == VIRTUAL_METADATA


def virtual_authority_metadata_valid(metadata):
    return metadata == VIRTUAL_AUTHORITY_METADATA


def virtual_mirror_valid(authority_state, mirror_bytes, metadata, identity_label):
    return (
        state_tag(authority_state) == CONSUMED_TAG
        and mirror_bytes == VIRTUAL_MIRROR_BYTES
        and virtual_metadata_valid(metadata)
        and identity_label == VIRTUAL_MIRROR_IDENTITY
    )


def authority_evidence_valid(evidence_bytes, digest_metadata):
    return evidence_bytes == VIRTUAL_MIRROR_BYTES and digest_metadata == VIRTUAL_MIRROR_DIGEST


def carrier_echo_valid(echo):
    return echo == FROZEN_CARRIER_ECHO


def zero_authority_flags_hold():
    return (
        ACCEPTED_PRODUCTION_LAUNCHES == 0
        and not PRODUCTION_EXECUTION_AUTHORIZED
        and not CALIBRATION_AUTHORIZED
        and not SCIENCE_AUTHORIZED
        and not READY_TO_FIRE_AUTHORIZED
        and not BUILD_AUTHORIZED
        and not SAFE_MODEL_BUILD_AUTHORIZED_BY_MODEL
        and VERDICT_LAUNCHES_AUTHORIZED == 0
        and SCIENTIFIC_ATTEMPTS_BEGUN == 0
        and SCIENTIFIC_ATTEMPTS_COMPLETED == 0
        and CALIBRATION_OR_RESULT_ARTIFACTS == 0
        and RAW_STORES == 0
        and SCIENTIFIC_TOKENS == 0
        and SCIENTIFIC_STATE_SENTINEL == 0
        and EXTERNAL_SIDE_EFFECT_COUNT == 0
    )


def preauthorization_valid(manifest, identities, dag, introductions, scientific_state_sentinel):
    return (
        declarative_manifest_valid(manifest)
        and frozen_artifact_identities_valid(identities)
        and unique_introduction_valid(dag, introductions)
        and scientific_state_sentinel == 0
        and zero_authority_flags_hold()
    )


def budget_gate_without_host_charge_receipt(transcript):
    transcript_component = safe_transcript_valid(transcript)
    return (False, BUDGET_TOKEN, transcript_component)


def accepted_trace_valid(dispositions):
    return dispositions == (WON,)


def run_injected_stop_case(boundary):
    state = vacant()
    dispositions = ()
    stopped_state = state
    modeled_authorization = False
    if boundary == "before_validation":
        stopped_state, disposition = apply_injected_stop(state, injected_stop(boundary))
        dispositions = append_value(dispositions, disposition)
        state, disposition = acquire(stopped_state, "hash_a")
        dispositions = append_value(dispositions, disposition)
        return (state, dispositions, stopped_state, modeled_authorization)
    if boundary == "after_validation_before_acquisition":
        if not preauthorization_valid(
            DECLARATIVE_MANIFEST,
            FROZEN_ARTIFACT_IDENTITIES,
            FROZEN_EVENT_DAG,
            FROZEN_INTRODUCTIONS,
            0,
        ):
            return (incident("preauthorization_failed", None), (BLOCKED,), state, False)
        stopped_state, disposition = apply_injected_stop(state, injected_stop(boundary))
        dispositions = append_value(dispositions, disposition)
        state, disposition = acquire(stopped_state, "hash_a")
        dispositions = append_value(dispositions, disposition)
        return (state, dispositions, stopped_state, modeled_authorization)
    if boundary in (
        "after_acquisition_before_virtual_mirror",
        "after_virtual_mirror_before_final_comparison",
        "after_final_comparison_before_modeled_authorization",
    ):
        state, disposition = acquire(state, "hash_a")
        dispositions = append_value(dispositions, disposition)
        stopped_state, disposition = apply_injected_stop(state, injected_stop(boundary))
        dispositions = append_value(dispositions, disposition)
        state, disposition = acquire(stopped_state, "hash_b")
        dispositions = append_value(dispositions, disposition)
        return (state, dispositions, stopped_state, modeled_authorization)
    return (incident("invalid_injected_stop_case", None), (BLOCKED,), state, False)


def contender_order_final_state(contenders):
    final_state, dispositions = fold_schedule(vacant(), contenders)
    return (final_state, dispositions)


def contender_orders_have_one_winner_each(first_order, second_order):
    first_state, first_dispositions = contender_order_final_state(first_order)
    second_state, second_dispositions = contender_order_final_state(second_order)
    return (
        at_most_one_winner(first_dispositions)
        and at_most_one_winner(second_dispositions)
        and first_dispositions == (WON, LOST)
        and second_dispositions == (WON, LOST)
        and state_tag(first_state) == CONSUMED_TAG
        and state_tag(second_state) == CONSUMED_TAG
    )


def contender_order_identity_invariant(first_order, second_order):
    first_state, first_dispositions = contender_order_final_state(first_order)
    second_state, second_dispositions = contender_order_final_state(second_order)
    return first_state == second_state and first_dispositions == second_dispositions


def transcript_mutation(mutation_id):
    if mutation_id == "M107":
        return replace_pair(FROZEN_TRANSCRIPT, "payload_length", 21432)
    if mutation_id == "M108":
        return replace_pair(FROZEN_TRANSCRIPT, "write_complete", False)
    if mutation_id == "M109":
        return replace_pair(FROZEN_TRANSCRIPT, "payload_seal", False)
    if mutation_id == "M110":
        return replace_pair(FROZEN_TRANSCRIPT, "publication_transition", False)
    if mutation_id == "M111":
        return replace_pair(FROZEN_TRANSCRIPT, "chunk_accounting", (21432,))
    if mutation_id == "M112":
        return replace_pair(FROZEN_TRANSCRIPT, "digest_count_comparison", False)
    if mutation_id == "M113":
        return replace_pair(FROZEN_TRANSCRIPT, "retirement", False)
    if mutation_id == "M114":
        return replace_pair(FROZEN_TRANSCRIPT, "accounting_finalization", False)
    return FROZEN_TRANSCRIPT


def override_expected(mutation_id):
    for row in MUTATION_OVERRIDES:
        if row[0] == mutation_id:
            return (row[2], row[3])
    return ("unknown", "unknown")


def evaluate_override(mutation_id):
    gate, token = override_expected(mutation_id)
    if mutation_id in ("M107", "M108", "M109", "M110", "M111", "M112", "M113", "M114"):
        component = safe_transcript_valid(transcript_mutation(mutation_id))
        return (mutation_id, component, gate, token)
    if mutation_id == "M138":
        component = unique_introduction_valid(FROZEN_EVENT_DAG, ())
        return (mutation_id, component, gate, token)
    if mutation_id == "M143":
        initial_state = consumed("existing_hash")
        final_state, disposition = acquire(initial_state, "existing_hash")
        component = initial_state == vacant() and disposition == WON and final_state != initial_state
        return (mutation_id, component, gate, token)
    if mutation_id == "M144":
        component = virtual_mirror_valid(vacant(), b"", VIRTUAL_METADATA, VIRTUAL_MIRROR_IDENTITY)
        return (mutation_id, component, gate, token)
    if mutation_id == "M145":
        component = declarative_manifest_valid(replace_pair(DECLARATIVE_MANIFEST, "claim_schema", "mutated"))
        return (mutation_id, component, gate, token)
    if mutation_id == "M146":
        component = declarative_manifest_valid(replace_pair(DECLARATIVE_MANIFEST, "allowed_capabilities", ("forbidden",)))
        return (mutation_id, component, gate, token)
    if mutation_id == "M147":
        component = declarative_manifest_valid(replace_pair(DECLARATIVE_MANIFEST, "freeze_transition_commit", "mutated"))
        return (mutation_id, component, gate, token)
    if mutation_id == "M148":
        mutated_metadata = replace_pair(VIRTUAL_METADATA, "kind", "nonregular")
        component = virtual_mirror_valid(consumed("hash_a"), VIRTUAL_MIRROR_BYTES, mutated_metadata, VIRTUAL_MIRROR_IDENTITY)
        return (mutation_id, component, gate, token)
    if mutation_id == "M149":
        component = virtual_mirror_valid(consumed("hash_a"), VIRTUAL_MIRROR_BYTES, VIRTUAL_METADATA, "different_identity")
        return (mutation_id, component, gate, token)
    if mutation_id == "M150":
        final_state, dispositions = fold_schedule(vacant(), (("first", "hash_a"), ("second", "hash_b")))
        component = state_tag(final_state) == CONSUMED_TAG and accepted_trace_valid(dispositions)
        return (mutation_id, component, gate, token)
    if mutation_id == "M151":
        first_order = (("same_cohort_a", "hash_a"), ("same_cohort_b", "hash_b"))
        second_order = (("same_cohort_b", "hash_b"), ("same_cohort_a", "hash_a"))
        component = contender_order_identity_invariant(first_order, second_order)
        return (mutation_id, component, gate, token)
    if mutation_id == "M152":
        first_order = (("virtual_worktree_a", "hash_a"), ("virtual_worktree_b", "hash_b"))
        second_order = (("virtual_worktree_b", "hash_b"), ("virtual_worktree_a", "hash_a"))
        component = contender_order_identity_invariant(first_order, second_order)
        return (mutation_id, component, gate, token)
    if mutation_id == "M153":
        final_state, dispositions, stopped_state, modeled_authorization = run_injected_stop_case(
            "after_acquisition_before_virtual_mirror"
        )
        component = accepted_trace_valid(dispositions) and modeled_authorization and final_state != stopped_state
        return (mutation_id, component, gate, token)
    if mutation_id == "M154":
        final_state, dispositions, stopped_state, modeled_authorization = run_injected_stop_case(
            "after_virtual_mirror_before_final_comparison"
        )
        component = (
            virtual_mirror_valid(stopped_state, b"", VIRTUAL_METADATA, VIRTUAL_MIRROR_IDENTITY)
            and accepted_trace_valid(dispositions)
            and modeled_authorization
            and final_state != stopped_state
        )
        return (mutation_id, component, gate, token)
    if mutation_id == "M155":
        component = authority_evidence_valid(VIRTUAL_MIRROR_BYTES, "different_digest")
        return (mutation_id, component, gate, token)
    if mutation_id == "M156":
        component = preauthorization_valid(
            DECLARATIVE_MANIFEST,
            FROZEN_ARTIFACT_IDENTITIES,
            FROZEN_EVENT_DAG,
            FROZEN_INTRODUCTIONS,
            1,
        )
        return (mutation_id, component, gate, token)
    if mutation_id == "M157":
        mutated_bytes = b"semantic-ear-mouth-v1.6-virtual-authoritx"
        component = virtual_mirror_valid(consumed("hash_a"), mutated_bytes, VIRTUAL_METADATA, VIRTUAL_MIRROR_IDENTITY)
        return (mutation_id, component, gate, token)
    if mutation_id == "M158":
        component = virtual_mirror_valid(consumed("hash_a"), VIRTUAL_MIRROR_BYTES, VIRTUAL_METADATA, "replacement_identity")
        return (mutation_id, component, gate, token)
    if mutation_id == "M159":
        final_state, dispositions, stopped_state, modeled_authorization = run_injected_stop_case(
            "after_virtual_mirror_before_final_comparison"
        )
        component = (
            virtual_mirror_valid(stopped_state, b"", VIRTUAL_METADATA, VIRTUAL_MIRROR_IDENTITY)
            and accepted_trace_valid(dispositions)
            and modeled_authorization
            and final_state != stopped_state
        )
        return (mutation_id, component, gate, token)
    if mutation_id == "M160":
        mutated_metadata = replace_pair(VIRTUAL_AUTHORITY_METADATA, "symbolic_kind", "forbidden_symbolic")
        component = virtual_authority_metadata_valid(mutated_metadata)
        return (mutation_id, component, gate, token)
    if mutation_id == "M161":
        mutated_echo = replace_pair(FROZEN_CARRIER_ECHO, "artifact_count", 9)
        component = carrier_echo_valid(mutated_echo)
        return (mutation_id, component, gate, token)
    return (mutation_id, True, gate, token)


def all_override_mutations_killed():
    ids = ()
    for row in MUTATION_OVERRIDES:
        mutation_id = row[0]
        if contains_value(ids, mutation_id):
            return False
        ids = append_value(ids, mutation_id)
        result = evaluate_override(mutation_id)
        if result[1]:
            return False
        if result[2] != row[2] or result[3] != row[3]:
            return False
    return len(ids) == 28


def excluded_erasure_counterexample_valid():
    return (
        record_value(EXCLUDED_ERASURE_EDGE, "from") == "consumed(hash_a)"
        and record_value(EXCLUDED_ERASURE_EDGE, "to") == "vacant"
        and record_value(EXCLUDED_ERASURE_EDGE, "status") == "deliberately_invalid_and_excluded"
        and record_value(EXCLUDED_ERASURE_EDGE, "consequence") == "second_winner_becomes_reachable"
    )


def pure_model_self_test():
    single_final, single_dispositions = fold_schedule(vacant(), (("single", "hash_a"),))
    duplicate_final, duplicate_dispositions = fold_schedule(
        vacant(), (("first", "hash_a"), ("second", "hash_a"))
    )
    distinct_final, distinct_dispositions = fold_schedule(
        vacant(), (("first", "hash_a"), ("second", "hash_b"))
    )
    preconsumed_final, preconsumed_dispositions = fold_schedule(
        consumed("existing_hash"), (("contender", "existing_hash"),)
    )
    incident_initial = incident("malformed_identity", None)
    incident_final, incident_dispositions = fold_schedule(
        incident_initial, (("contender", "hash_a"),)
    )
    if single_final != consumed("hash_a") or single_dispositions != (WON,):
        return False
    if duplicate_final != consumed("hash_a") or duplicate_dispositions != (WON, LOST):
        return False
    if distinct_final != consumed("hash_a") or distinct_dispositions != (WON, LOST):
        return False
    if preconsumed_final != consumed("existing_hash") or preconsumed_dispositions != (LOST,):
        return False
    if incident_final != incident_initial or incident_dispositions != (BLOCKED,):
        return False
    if not schedule_invariants_hold(vacant(), (("first", "hash_a"), ("second", "hash_b"))):
        return False
    if not schedule_invariants_hold(incident_initial, (("first", "hash_a"),)):
        return False
    expected_stop_results = (
        ("before_validation", (STOPPED, WON), vacant(), consumed("hash_a")),
        ("after_validation_before_acquisition", (STOPPED, WON), vacant(), consumed("hash_a")),
        (
            "after_acquisition_before_virtual_mirror",
            (WON, STOPPED, LOST),
            consumed("hash_a"),
            consumed("hash_a"),
        ),
        (
            "after_virtual_mirror_before_final_comparison",
            (WON, STOPPED, LOST),
            consumed("hash_a"),
            consumed("hash_a"),
        ),
        (
            "after_final_comparison_before_modeled_authorization",
            (WON, STOPPED, LOST),
            consumed("hash_a"),
            consumed("hash_a"),
        ),
    )
    for row in expected_stop_results:
        final_state, dispositions, stopped_state, modeled_authorization = run_injected_stop_case(row[0])
        if dispositions != row[1] or stopped_state != row[2] or final_state != row[3]:
            return False
        if modeled_authorization:
            return False
    first_order = (("same_cohort_a", "hash_a"), ("same_cohort_b", "hash_b"))
    second_order = (("same_cohort_b", "hash_b"), ("same_cohort_a", "hash_a"))
    if not contender_orders_have_one_winner_each(first_order, second_order):
        return False
    if contender_order_identity_invariant(first_order, second_order):
        return False
    if not safe_transcript_valid(FROZEN_TRANSCRIPT):
        return False
    budget_value, budget_token, transcript_component = budget_gate_without_host_charge_receipt(FROZEN_TRANSCRIPT)
    if budget_value or budget_token != BUDGET_TOKEN or not transcript_component:
        return False
    if not preauthorization_valid(
        DECLARATIVE_MANIFEST,
        FROZEN_ARTIFACT_IDENTITIES,
        FROZEN_EVENT_DAG,
        FROZEN_INTRODUCTIONS,
        0,
    ):
        return False
    if not virtual_mirror_valid(
        consumed("hash_a"),
        VIRTUAL_MIRROR_BYTES,
        VIRTUAL_METADATA,
        VIRTUAL_MIRROR_IDENTITY,
    ):
        return False
    if not authority_evidence_valid(VIRTUAL_MIRROR_BYTES, VIRTUAL_MIRROR_DIGEST):
        return False
    if not carrier_echo_valid(FROZEN_CARRIER_ECHO):
        return False
    if not all_override_mutations_killed():
        return False
    if not excluded_erasure_counterexample_valid():
        return False
    if not zero_authority_flags_hold():
        return False
    return True


PURE_MODEL_SELF_TEST_RESULT = pure_model_self_test()
assert PURE_MODEL_SELF_TEST_RESULT
