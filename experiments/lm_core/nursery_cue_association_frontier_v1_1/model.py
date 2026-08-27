"""V1.1 identity and fresh-seed namespace over the activated V1 mechanics."""

from __future__ import annotations

import hashlib
from typing import Any

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1 import model as v1


EXPERIMENT_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1"
PROTOCOL_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_GOVERNED"
COMMAND_ID = "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_SCIENTIFIC"

# Textual custody only. Conversion remains guarded behind executor custody.
SCIENTIFIC_SEED_TEXT = (
    "2026083001",
    "2026083002",
    "2026083003",
    "2026083004",
)
SYNTHETIC_SEED = v1.SYNTHETIC_SEED

# These exact objects are the activated completion-gated mechanics.  The
# successor changes neither label timing nor running-mean learning bytes.
completion_gated_observation = v1.completion_gated_observation
train_association = v1.train_association
TRAIN_COMPLETION_DURATION = v1.TRAIN_COMPLETION_DURATION
TRAINING_LEARNING_RULE = v1.TRAINING_LEARNING_RULE

AssociationError = v1.AssociationError
require = v1.require
sha256_bytes = v1.sha256_bytes
v2 = v1.v2
N = v1.N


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
        v1.PAIR_PERTURBATION_RMS,
    )[0]


def direct_perturbations(master_seed: int, target: int, count: int) -> np.ndarray:
    return _exact_rms(
        master_seed,
        f"target={target}/stream=direct-initial",
        count,
        v1.DIRECT_PERTURBATION_RMS,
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
    """Delegate every non-identity mechanic directly to activated V1."""

    return getattr(v1, name)
