"""Cue-association plasticity over the exact reviewed V2 multiwell mechanics.

The memory carrier, graph, phase ruler, source cue, and RK4 step are direct V2
objects.  Plasticity is confined to one separate directed source-to-output
complex correlation pathway.  Training never changes the carrier's supplied
gap rows.  At release the cue, teacher clamp, and association drive are all
removed, leaving the original autonomous V2 carrier.
"""

from __future__ import annotations

import hashlib
import math
import time
from typing import Any, Iterable, Sequence

import numpy as np

from experiments.lm_core.nursery_multiwell_append_recall_v2 import model as v2


EXPERIMENT_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1"
PROTOCOL_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_GOVERNED"
COMMAND_ID = "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_SCIENTIFIC"

# Textual custody only. Conversion is guarded and occurs after executor custody.
SCIENTIFIC_SEED_TEXT = (
    "2026082901",
    "2026082902",
    "2026082903",
    "2026082904",
)
SYNTHETIC_SEED = 990307

ALL_PREFIXES = (1, 2, 3, 4, 5)
FRONTIER_PREFIXES = (2, 3, 4, 5)
P1_SENTINEL = 6
PAIR_PERTURBATION_RMS = 0.10
DIRECT_PERTURBATION_RMS = 0.20
DIRECT_REPLICATES = 16

# Frozen training: no sweep, early stop, selection set, or adaptive schedule.
TRAIN_TARGET_CLAMP_SCHEDULE = (8.0, 4.0, 2.0, 1.0)
TRAIN_STAGE_DURATION = 0.25
ASSOCIATION_DRIVE_STRENGTH = 8.0
HALF_CUE_STRENGTH = 4.0
DROPOUT_SOURCE_MASK = (True, False, True, False, True, False, True)

# Exact V2 thresholds, reused without relaxation.
CUE_FIDELITY_MIN = 0.75
CUE_OUTPUT_ERROR_MAX = 0.25
CUE_COMPARATOR_ADVANTAGE_MIN = 0.30
RELEASE_FIDELITY_MIN = 0.75
RELEASE_OUTPUT_ERROR_MAX = 0.25
RELEASE_FIDELITY_DROP_MAX = 0.05
WRONG_CUE_TARGET_FIDELITY_MAX = 0.25
DIRECT_CORRECT_MIN = 15
DIRECT_TERMINAL_TO_INITIAL_RATIO_MAX = 0.10
DIRECT_TERMINAL_ERROR_MAX = 0.03
TIE_TOLERANCE = 1e-12

TERMINAL_TOKENS = (
    "CUE_ASSOCIATION_DIRECT_BASIN_CONTROL_FAILED",
    "CUE_ASSOCIATION_ORACLE_NO_ENTRY",
    "CUE_ASSOCIATION_ORACLE_NO_RELEASE_RETENTION",
    "CUE_ASSOCIATION_WRONG_CUE_SPECIFICITY_FAILED",
    "CUE_ASSOCIATION_FRONTIER_NONMONOTONE_PATTERN",
    "SUPPORTED_ORACLE_ENTRY_NO_LEARNED_CUE_ENTRY",
    "LEARNED_CUE_ENTRY_NO_AUTONOMOUS_RETENTION",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P2",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P3",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P4",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5",
)
INVALID_ASSAY_TOKEN = "INVALID_ASSAY"


# The reviewed carrier remains one object, not a rewritten cousin.
AssociationError = v2.MultiwellError
require = v2.require
stable_json_bytes = v2.stable_json_bytes
sha256_bytes = v2.sha256_bytes
digest_float64 = v2.digest_float64
all_finite = v2.all_finite
wrap = v2.wrap
graph_census = v2.graph_census
validate_graph = v2.validate_graph
harmonic_state = v2.harmonic_state
desired_gap_row = v2.desired_gap_row
MemoryBank = v2.MemoryBank
Carrier = v2.Carrier
carrier_energy = v2.carrier_energy
carrier_drift = v2.carrier_drift
validate_structural_census = v2.validate_structural_census
evolve_rk4 = v2.evolve_rk4
padded_carrier = v2.padded_carrier
relational_error = v2.relational_error
output_error = v2.output_error
classify_modes = v2.classify_modes
cue_initial_state = v2.cue_initial_state

N = v2.N
N_SOURCE = v2.N_SOURCE
N_OUTPUT = v2.N_OUTPUT
DT = v2.DT
CUE_DURATION = v2.CUE_DURATION
RELEASE_DURATION = v2.WITHDRAW_DURATION
CUE_STRENGTH = v2.CUE_STRENGTH
TRANSVERSE_GATE = v2.TRANSVERSE_GATE
EXPECTED_STRUCTURAL_CENSUS_SHA256 = v2.EXPECTED_STRUCTURAL_CENSUS_SHA256

# The completion-gated repair changes label timing only.  It deliberately
# reuses the already-frozen autonomous withdrawal interval.
TRAIN_COMPLETION_DURATION = RELEASE_DURATION
TRAINING_LEARNING_RULE = (
    "completion_gated_online_running_mean(exp(i*(output_phase-source_phase)))"
)


def stable_seed(master_seed: int, purpose: str) -> int:
    lowered = purpose.lower()
    for forbidden in (
        "arm",
        "prefix",
        "outcome",
        "terminal",
        "passed",
        "failed",
    ):
        require(forbidden not in lowered, f"RNG purpose contains forbidden factor {forbidden}")
    raw = hashlib.sha256(f"{PROTOCOL_ID}/{master_seed}/{purpose}".encode()).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(stable_seed(master_seed, purpose)))


def _exact_rms(master_seed: int, purpose: str, count: int, rms: float) -> np.ndarray:
    require(count > 0 and rms > 0.0, "invalid perturbation request")
    raw = rng_for(master_seed, purpose).standard_normal((count, N))
    centered = v2.gauge_center(raw)
    norms = np.sqrt(np.mean(centered**2, axis=-1, keepdims=True))
    require(bool(np.all(norms > 1e-15)), "degenerate perturbation")
    result = centered * (rms / norms)
    require(
        bool(np.allclose(np.sqrt(np.mean(result**2, axis=-1)), rms, atol=1e-14, rtol=0.0)),
        "perturbation RMS drift",
    )
    return result


def pair_perturbation(master_seed: int, target: int, distractor: int) -> np.ndarray:
    return _exact_rms(
        master_seed,
        f"target={target}/distractor={distractor}/stream=cue-initial",
        1,
        PAIR_PERTURBATION_RMS,
    )[0]


def direct_perturbations(master_seed: int, target: int, count: int) -> np.ndarray:
    return _exact_rms(
        master_seed,
        f"target={target}/stream=direct-initial",
        count,
        DIRECT_PERTURBATION_RMS,
    )


def prefix_addresses(prefix: int) -> tuple[int, ...]:
    require(prefix in ALL_PREFIXES, "prefix outside frozen ladder")
    return tuple(range(1, prefix + 1))


def pair_addresses(prefix: int) -> tuple[tuple[int, int], ...]:
    require(prefix in FRONTIER_PREFIXES, "pair prefix outside addressability ladder")
    addresses = prefix_addresses(prefix)
    return tuple(
        (target, distractor)
        for target in addresses
        for distractor in addresses
        if distractor != target
    )


def shared_carrier(prefix: int) -> Carrier:
    return Carrier("product", MemoryBank.prefix(prefix))


def target_oracle_carrier(target: int) -> Carrier:
    require(target in v2.STORED_ADDRESSES, "oracle target outside supplied bank")
    return Carrier("product", MemoryBank((target,), desired_gap_row(target)[None, :]))


def seed_commitment(seed_text: str) -> str:
    require(seed_text.isdigit() and 6 <= len(seed_text) <= 20, "seed text custody drift")
    return sha256_bytes(f"{PROTOCOL_ID}/{seed_text}".encode())


def scientific_seed_values(*, executor_custody: bool) -> tuple[int, ...]:
    require(executor_custody, "scientific seed conversion requires executor custody")
    return tuple(int(value) for value in SCIENTIFIC_SEED_TEXT)


def zero_association() -> np.ndarray:
    return np.zeros((N_OUTPUT, N_SOURCE), dtype=np.complex128)


def association_digest(association: np.ndarray) -> str:
    matrix = np.asarray(association, dtype=np.complex128)
    require(matrix.shape == (N_OUTPUT, N_SOURCE), "association shape drift")
    packed = np.stack((matrix.real, matrix.imag), axis=-1)
    return digest_float64(packed)


def local_correlation(state: np.ndarray) -> np.ndarray:
    """Local cue/output co-occurrence phasor, with no target label in the update."""

    theta = np.asarray(state, dtype=np.float64)
    require(theta.shape == (N,), "training endpoint shape drift")
    source = theta[:N_SOURCE]
    output = theta[N_SOURCE:]
    return np.exp(1j * (output[:, None] - source[None, :]))


def _association_output_drift(
    state: np.ndarray, association: np.ndarray, source_mask: np.ndarray
) -> np.ndarray:
    theta = np.asarray(state, dtype=np.float64)
    matrix = np.asarray(association, dtype=np.complex128)
    mask = np.asarray(source_mask, dtype=np.float64)
    require(theta.shape[-1] == N, "association state width drift")
    require(matrix.shape == theta.shape[:-1] + (N_OUTPUT, N_SOURCE), "association batch shape drift")
    require(mask.shape == theta.shape[:-1] + (N_SOURCE,), "association mask shape drift")
    source = theta[..., :N_SOURCE]
    output = theta[..., N_SOURCE:]
    phase = np.exp(1j * (source[..., None, :] - output[..., :, None]))
    return np.sum(np.imag(matrix * phase) * mask[..., None, :], axis=-1) / N_SOURCE


def association_drift_batched(
    state: np.ndarray,
    carrier_rows: np.ndarray,
    carrier_active: np.ndarray,
    carrier_additive: np.ndarray,
    associations: np.ndarray,
    *,
    cue_targets: np.ndarray,
    cue_strengths: np.ndarray,
    source_masks: np.ndarray,
    association_strengths: np.ndarray,
    output_targets: np.ndarray | None = None,
    output_clamp_strengths: np.ndarray | None = None,
) -> np.ndarray:
    theta = np.asarray(state, dtype=np.float64)
    batch = theta.shape[0]
    require(theta.shape == (batch, N), "association batch state drift")
    base = v2.batched_carrier_drift(
        theta,
        carrier_rows,
        carrier_active,
        carrier_additive,
    )
    targets = np.asarray(cue_targets, dtype=np.float64)
    strengths = np.asarray(cue_strengths, dtype=np.float64)
    masks = np.asarray(source_masks, dtype=np.float64)
    association_gains = np.asarray(association_strengths, dtype=np.float64)
    require(targets.shape == theta.shape, "cue target batch drift")
    require(strengths.shape == (batch,), "cue strength batch drift")
    require(masks.shape == (batch, N_SOURCE), "source mask batch drift")
    require(association_gains.shape == (batch,), "association strength batch drift")
    base[:, :N_SOURCE] += (
        strengths[:, None]
        * masks
        * np.sin(targets[:, :N_SOURCE] - theta[:, :N_SOURCE])
    )
    base[:, N_SOURCE:] += association_gains[:, None] * _association_output_drift(
        theta, associations, masks
    )
    if output_targets is not None:
        teacher = np.asarray(output_targets, dtype=np.float64)
        teacher_strength = np.asarray(output_clamp_strengths, dtype=np.float64)
        require(teacher.shape == theta.shape, "teacher target batch drift")
        require(teacher_strength.shape == (batch,), "teacher strength batch drift")
        base[:, N_SOURCE:] += teacher_strength[:, None] * np.sin(
            teacher[:, N_SOURCE:] - theta[:, N_SOURCE:]
        )
    require(bool(np.isfinite(base).all()), "nonfinite association drift")
    return base


def evolve_association_rk4_batched(
    initial: np.ndarray,
    carrier_rows: np.ndarray,
    carrier_active: np.ndarray,
    carrier_additive: np.ndarray,
    associations: np.ndarray,
    *,
    duration: float,
    cue_targets: np.ndarray,
    cue_strengths: np.ndarray,
    source_masks: np.ndarray,
    association_strengths: np.ndarray,
    output_targets: np.ndarray | None = None,
    output_clamp_strengths: np.ndarray | None = None,
    deadline: float | None = None,
) -> np.ndarray:
    require(duration > 0.0, "invalid association integration duration")
    steps = int(round(duration / DT))
    require(abs(steps * DT - duration) <= 1e-12, "association duration is not an exact step multiple")
    state = wrap(np.asarray(initial, dtype=np.float64)).copy()

    def drift(value: np.ndarray) -> np.ndarray:
        return association_drift_batched(
            value,
            carrier_rows,
            carrier_active,
            carrier_additive,
            associations,
            cue_targets=cue_targets,
            cue_strengths=cue_strengths,
            source_masks=source_masks,
            association_strengths=association_strengths,
            output_targets=output_targets,
            output_clamp_strengths=output_clamp_strengths,
        )

    for step in range(steps):
        if deadline is not None and step % 64 == 0:
            require(time.monotonic() < deadline, "association phase exceeded internal deadline")
        k1 = drift(state)
        k2 = drift(wrap(state + 0.5 * DT * k1))
        k3 = drift(wrap(state + 0.5 * DT * k2))
        k4 = drift(wrap(state + DT * k3))
        state = wrap(state + (DT / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
    require(bool(np.isfinite(state).all()), "association integrator produced nonfinite state")
    return state


def completion_gated_observation(
    transient_endpoint: np.ndarray,
    carrier: Carrier,
    *,
    deadline: float | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Complete with the carrier alone, then expose one local plasticity label.

    This gate intentionally accepts neither an association nor a target.  The
    teacher-clamped transient state is therefore not a plasticity sample, and
    the completion interval has no cue, teacher, or association drive.
    """

    completed = evolve_rk4(
        transient_endpoint,
        carrier,
        duration=TRAIN_COMPLETION_DURATION,
        dt=DT,
        deadline=deadline,
    )
    return completed, local_correlation(completed)


def train_association(prefix: int, *, deadline: float | None = None) -> tuple[np.ndarray, dict[str, Any]]:
    """Completion-gated running-mean co-training, target order 1..P."""

    carrier = shared_carrier(prefix)
    before = carrier.bank.digest()
    association = zero_association()
    presentations = 0
    endpoint_digests: list[dict[str, Any]] = []
    addresses = prefix_addresses(prefix)
    for clamp_strength in TRAIN_TARGET_CLAMP_SCHEDULE:
        for target in addresses:
            distractor = target % prefix + 1 if prefix > 1 else P1_SENTINEL
            initial = cue_initial_state(target, distractor, np.zeros(N, dtype=np.float64))
            row, active, additive = padded_carrier(carrier)
            transient_endpoint = evolve_association_rk4_batched(
                initial[None, :],
                row[None, ...],
                active[None, ...],
                np.asarray([additive], dtype=bool),
                association[None, ...],
                duration=TRAIN_STAGE_DURATION,
                cue_targets=harmonic_state(target)[None, :],
                cue_strengths=np.asarray([CUE_STRENGTH]),
                source_masks=np.ones((1, N_SOURCE), dtype=float),
                association_strengths=np.asarray([ASSOCIATION_DRIVE_STRENGTH]),
                output_targets=harmonic_state(target)[None, :],
                output_clamp_strengths=np.asarray([clamp_strength]),
                deadline=deadline,
            )[0]
            _completed_endpoint, observation = completion_gated_observation(
                transient_endpoint,
                carrier,
                deadline=deadline,
            )
            presentations += 1
            association += (observation - association) / presentations
            endpoint_digests.append(
                {
                    "clamp_strength": clamp_strength,
                    # Preserve the established receipt field's transient
                    # meaning; label timing is enforced by source and tests.
                    "endpoint_sha256": digest_float64(transient_endpoint),
                    "presentation": presentations,
                    "target": target,
                }
            )
    require(before == carrier.bank.digest(), "association training mutated memory carrier")
    receipt = {
        "association_sha256": association_digest(association),
        "carrier_bytes_preserved": True,
        "endpoint_receipts": endpoint_digests,
        "learning_rule": TRAINING_LEARNING_RULE,
        "presentation_count": presentations,
        "target_clamp_schedule": list(TRAIN_TARGET_CLAMP_SCHEDULE),
        "target_order": list(addresses),
    }
    return association, receipt


def _distance_vector(state: np.ndarray, addresses: Sequence[int], *, output_only: bool) -> list[float]:
    scorer = output_error if output_only else relational_error
    return [float(scorer(state, harmonic_state(address))) for address in addresses]


def endpoint_receipt(state: np.ndarray, prefix: int, requested: int) -> dict[str, Any]:
    theta = np.asarray(state, dtype=np.float64)
    require(theta.shape == (N,) and bool(np.isfinite(theta).all()), "endpoint state drift")
    addresses = prefix_addresses(prefix)
    full = _distance_vector(theta, addresses, output_only=False)
    output = _distance_vector(theta, addresses, output_only=True)

    def ranking(distances: Sequence[float]) -> tuple[int, float | None, int, bool]:
        order = sorted(range(len(addresses)), key=lambda index: (float(distances[index]), addresses[index]))
        margin = None if len(order) == 1 else float(distances[order[1]] - distances[order[0]])
        unique = margin is None or margin > TIE_TOLERANCE
        return addresses[order[0]], margin, order.index(addresses.index(requested)) + 1, unique

    full_best, full_margin, full_rank, full_unique = ranking(full)
    output_best, output_margin, output_rank, output_unique = ranking(output)
    requested_index = addresses.index(requested)
    return {
        "addresses": list(addresses),
        "full_closest_address": full_best,
        "full_distance_by_address": full,
        "full_margin_to_second": full_margin,
        "full_requested_rank": full_rank,
        "full_unique": full_unique,
        "output_closest_address": output_best,
        "output_distance_by_address": output,
        "output_margin_to_second": output_margin,
        "output_requested_error": output[requested_index],
        "output_requested_rank": output_rank,
        "output_unique": output_unique,
        "requested": requested,
        "requested_output_correct": bool(output_unique and output_best == requested),
        "state_sha256": digest_float64(theta),
    }


def median(values: Iterable[float]) -> float:
    rows = np.asarray(list(values), dtype=np.float64)
    require(rows.size > 0 and bool(np.isfinite(rows).all()), "empty/nonfinite median")
    return float(np.median(rows))


def transport_summary(
    cue_receipts: Sequence[dict[str, Any]],
    release_receipts: Sequence[dict[str, Any]],
    no_cue_receipts: Sequence[dict[str, Any]],
    untrained_receipts: Sequence[dict[str, Any]] | None,
) -> dict[str, Any]:
    count = len(cue_receipts)
    require(count > 0 and len(release_receipts) == len(no_cue_receipts) == count, "transport census drift")
    cue_correct = sum(bool(row["requested_output_correct"]) for row in cue_receipts)
    release_correct = sum(bool(row["requested_output_correct"]) for row in release_receipts)
    cue_fidelity = cue_correct / count
    release_fidelity = release_correct / count
    cue_error = median(row["output_requested_error"] for row in cue_receipts)
    release_error = median(row["output_requested_error"] for row in release_receipts)
    no_cue_advantage = median(
        1.0 - cue["output_requested_error"] / max(control["output_requested_error"], 1e-15)
        for cue, control in zip(cue_receipts, no_cue_receipts, strict=True)
    )
    untrained_advantage: float | None = None
    if untrained_receipts is not None:
        require(len(untrained_receipts) == count, "untrained comparator census drift")
        untrained_advantage = median(
            1.0 - cue["output_requested_error"] / max(control["output_requested_error"], 1e-15)
            for cue, control in zip(cue_receipts, untrained_receipts, strict=True)
        )
    entry_passed = bool(
        cue_fidelity >= CUE_FIDELITY_MIN
        and cue_error <= CUE_OUTPUT_ERROR_MAX
        and no_cue_advantage >= CUE_COMPARATOR_ADVANTAGE_MIN
        and (
            untrained_advantage is None
            or untrained_advantage >= CUE_COMPARATOR_ADVANTAGE_MIN
        )
    )
    fidelity_drop = cue_fidelity - release_fidelity
    release_passed = bool(
        release_fidelity >= RELEASE_FIDELITY_MIN
        and release_error <= RELEASE_OUTPUT_ERROR_MAX
        and fidelity_drop <= RELEASE_FIDELITY_DROP_MAX + 1e-15
    )
    return {
        "cue_correct": cue_correct,
        "cue_fidelity": cue_fidelity,
        "cue_output_error_median": cue_error,
        "entry_passed": entry_passed,
        "paired_no_cue_relative_advantage_median": no_cue_advantage,
        "paired_untrained_relative_advantage_median": untrained_advantage,
        "release_correct": release_correct,
        "release_fidelity": release_fidelity,
        "release_fidelity_drop": fidelity_drop,
        "release_output_error_median": release_error,
        "release_passed": release_passed,
        "retained_entry_passed": bool(entry_passed and release_passed),
        "trial_count": count,
    }


def wrong_cue_summary(release_receipts: Sequence[dict[str, Any]]) -> dict[str, Any]:
    require(bool(release_receipts), "wrong-cue receipt census drift")
    correct = sum(bool(row["requested_output_correct"]) for row in release_receipts)
    fidelity = correct / len(release_receipts)
    return {
        "passed": bool(fidelity <= WRONG_CUE_TARGET_FIDELITY_MAX),
        "release_target_correct": correct,
        "release_target_fidelity": fidelity,
        "trial_count": len(release_receipts),
    }


def direct_summary(initial: np.ndarray, terminal: np.ndarray, prefix: int, target: int) -> dict[str, Any]:
    addresses = prefix_addresses(prefix)
    correct, terminal_error = classify_modes(
        terminal, addresses, output_only=False, requested=target, tie_tolerance=TIE_TOLERANCE
    )
    initial_error = relational_error(initial, harmonic_state(target))
    initial_median = median(initial_error)
    terminal_median = median(terminal_error)
    count = len(initial)
    required = DIRECT_CORRECT_MIN if count == DIRECT_REPLICATES else count
    correct_count = int(np.count_nonzero(correct))
    ratio = terminal_median / max(initial_median, 1e-15)
    return {
        "correct": correct_count,
        "fidelity": correct_count / count,
        "initial_error_median": initial_median,
        "passed": bool(
            correct_count >= required
            and ratio <= DIRECT_TERMINAL_TO_INITIAL_RATIO_MAX
            and terminal_median <= DIRECT_TERMINAL_ERROR_MAX
        ),
        "replicates": count,
        "terminal_error_median": terminal_median,
        "terminal_to_initial_median_ratio": ratio,
    }


def is_initial_true_prefix(vector: Sequence[bool]) -> bool:
    require(len(vector) == len(FRONTIER_PREFIXES), "frontier vector length drift")
    seen_false = False
    for value in vector:
        require(type(value) is bool, "frontier vector type drift")
        if not value:
            seen_false = True
        elif seen_false:
            return False
    return True


def classify_terminal(
    *,
    direct_passed: bool,
    oracle_entry_passed: bool,
    oracle_retention_passed: bool,
    wrong_cue_passed: bool,
    entry_pass: Sequence[bool],
    retained_entry_pass: Sequence[bool],
) -> str:
    for value in (direct_passed, oracle_entry_passed, oracle_retention_passed, wrong_cue_passed):
        require(type(value) is bool, "terminal control boolean drift")
    entry = tuple(entry_pass)
    retained = tuple(retained_entry_pass)
    require(len(entry) == len(retained) == 4, "terminal vector census drift")
    require(
        all((not retain) or entered for entered, retain in zip(entry, retained, strict=True)),
        "retention cannot pass without entry",
    )
    if not direct_passed:
        return TERMINAL_TOKENS[0]
    if not oracle_entry_passed:
        return TERMINAL_TOKENS[1]
    if not oracle_retention_passed:
        return TERMINAL_TOKENS[2]
    if not wrong_cue_passed:
        return TERMINAL_TOKENS[3]
    if not is_initial_true_prefix(entry) or not is_initial_true_prefix(retained):
        return TERMINAL_TOKENS[4]
    if not any(entry):
        return TERMINAL_TOKENS[5]
    if not any(retained):
        return TERMINAL_TOKENS[6]
    patterns = {
        (True, False, False, False): TERMINAL_TOKENS[7],
        (True, True, False, False): TERMINAL_TOKENS[8],
        (True, True, True, False): TERMINAL_TOKENS[9],
        (True, True, True, True): TERMINAL_TOKENS[10],
    }
    require(retained in patterns, "retained frontier pattern drift")
    return patterns[retained]


validate_graph()
