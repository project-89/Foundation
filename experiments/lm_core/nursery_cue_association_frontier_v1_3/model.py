"""V1.3 identity and absolute oracle adjudication over exact V1.2 mechanics."""

from __future__ import annotations

import hashlib
from typing import Any, Iterable, Sequence

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    model as v1_2,
)


EXPERIMENT_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3"
PROTOCOL_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_GOVERNED"
COMMAND_ID = "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_SCIENTIFIC"

# Textual custody only. Conversion remains guarded behind executor custody.
# These tokens are pairwise distinct and disjoint from every V1.2 science token.
SCIENTIFIC_SEED_TEXT = (
    "2026090101",
    "2026090102",
    "2026090103",
    "2026090104",
)
SYNTHETIC_SEED = v1_2.SYNTHETIC_SEED

# The scientific machine, trainer, learned gates, aggregation law, and terminal
# vocabulary are the predecessor objects. V1.3 adds one control-specific
# adjudicator; it does not fork any dynamics or learned-arm semantics.
train_association = v1_2.train_association
transport_summary = v1_2.transport_summary
classify_terminal = v1_2.classify_terminal
TERMINAL_TOKENS = v1_2.TERMINAL_TOKENS
completion_gated_observation = v1_2.completion_gated_observation

AssociationError = v1_2.AssociationError
require = v1_2.require
sha256_bytes = v1_2.sha256_bytes
v2 = v1_2.v2
N = v1_2.N


def _median(values: Iterable[float]) -> float:
    rows = np.asarray(list(values), dtype=np.float64)
    require(rows.size > 0 and bool(np.isfinite(rows).all()), "empty/nonfinite median")
    return float(np.median(rows))


def oracle_transport_summary(
    cue_receipts: Sequence[dict[str, Any]],
    release_receipts: Sequence[dict[str, Any]],
    learned_no_cue_receipts: Sequence[dict[str, Any]],
) -> dict[str, Any]:
    """Adjudicate the target oracle absolutely; retain its relative diagnostic.

    ``entry_passed`` is exactly the cue fidelity/error conjunction.
    ``release_passed`` is exactly the release fidelity/error/drop conjunction.
    ``retained_entry_passed`` is exactly their conjunction. The paired
    oracle-versus-learned-no-cue ratio is computed and retained, but it has no
    path into any of those control booleans or the terminal token.
    """

    count = len(cue_receipts)
    require(
        count > 0
        and len(release_receipts) == count
        and len(learned_no_cue_receipts) == count,
        "oracle transport census drift",
    )
    cue_correct = sum(bool(row["requested_output_correct"]) for row in cue_receipts)
    release_correct = sum(
        bool(row["requested_output_correct"]) for row in release_receipts
    )
    cue_fidelity = cue_correct / count
    release_fidelity = release_correct / count
    cue_error = _median(row["output_requested_error"] for row in cue_receipts)
    release_error = _median(
        row["output_requested_error"] for row in release_receipts
    )
    no_cue_advantage = _median(
        1.0
        - cue["output_requested_error"]
        / max(control["output_requested_error"], 1e-15)
        for cue, control in zip(
            cue_receipts, learned_no_cue_receipts, strict=True
        )
    )
    entry_passed = bool(
        cue_fidelity >= v1_2.CUE_FIDELITY_MIN
        and cue_error <= v1_2.CUE_OUTPUT_ERROR_MAX
    )
    fidelity_drop = cue_fidelity - release_fidelity
    release_passed = bool(
        release_fidelity >= v1_2.RELEASE_FIDELITY_MIN
        and release_error <= v1_2.RELEASE_OUTPUT_ERROR_MAX
        and fidelity_drop <= v1_2.RELEASE_FIDELITY_DROP_MAX + 1e-15
    )
    return {
        "cue_correct": cue_correct,
        "cue_fidelity": cue_fidelity,
        "cue_output_error_median": cue_error,
        "entry_passed": entry_passed,
        "paired_no_cue_relative_advantage_median": no_cue_advantage,
        "paired_untrained_relative_advantage_median": None,
        "release_correct": release_correct,
        "release_fidelity": release_fidelity,
        "release_fidelity_drop": fidelity_drop,
        "release_output_error_median": release_error,
        "release_passed": release_passed,
        "retained_entry_passed": bool(entry_passed and release_passed),
        "trial_count": count,
    }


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
        require(
            forbidden not in lowered,
            f"RNG purpose contains forbidden factor {forbidden}",
        )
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
        bool(
            np.allclose(
                np.sqrt(np.mean(result**2, axis=-1)),
                rms,
                atol=1e-14,
                rtol=0.0,
            )
        ),
        "perturbation RMS drift",
    )
    return result


def pair_perturbation(master_seed: int, target: int, distractor: int) -> np.ndarray:
    return _exact_rms(
        master_seed,
        f"target={target}/distractor={distractor}/stream=cue-initial",
        1,
        v1_2.PAIR_PERTURBATION_RMS,
    )[0]


def direct_perturbations(master_seed: int, target: int, count: int) -> np.ndarray:
    return _exact_rms(
        master_seed,
        f"target={target}/stream=direct-initial",
        count,
        v1_2.DIRECT_PERTURBATION_RMS,
    )


def seed_commitment(seed_text: str) -> str:
    require(
        seed_text.isdigit() and 6 <= len(seed_text) <= 20,
        "seed text custody drift",
    )
    return sha256_bytes(f"{PROTOCOL_ID}/{seed_text}".encode())


def scientific_seed_values(*, executor_custody: bool) -> tuple[int, ...]:
    require(executor_custody, "scientific seed conversion requires executor custody")
    return tuple(int(value) for value in SCIENTIFIC_SEED_TEXT)


def __getattr__(name: str) -> Any:
    """Delegate every non-identity mechanic directly to immutable V1.2."""

    return getattr(v1_2, name)
