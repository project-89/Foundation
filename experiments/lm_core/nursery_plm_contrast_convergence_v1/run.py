#!/usr/bin/env python3
"""Run the frozen PLM contrast-convergence diagnostic."""

from __future__ import annotations

import argparse
import gc
import hashlib
import json
import os
import signal
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_plm_contrast_convergence_v1.model import (
    ARMS,
    ASSOCIATIONS,
    BETA,
    CHAINS,
    CLAMP_STRENGTH,
    COLLECTION_STEPS,
    CONFIGURATIONS,
    DT,
    FREE_BURNS,
    N,
    NUDGE,
    RHO,
    ROLES,
    SAMPLE_COUNT,
    SAMPLE_STRIDE,
    SIGNED_BURNS,
    all_finite,
    balanced_codes,
    build_carrier,
    classifier,
    complete_graph_mask,
    contraction_assay,
    contraction_gate,
    contrast_ensemble,
    digest_float64,
    edge_custody,
    joint_state,
    normalized_update,
    require,
    role_gates,
    stationarity_oracle,
    summarize_cell_ensemble,
    update_metrics,
)


SEEDS = (2026082523, 2026082524)
TIMEOUT_SECONDS = 180
RESULT_LIMIT_BYTES = 524_288
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_PLM_CONTRAST_CONVERGENCE_V1_DESIGN_2026-08-25.md"
)
HYPOTHESIS_RELATIVE = Path("experiments/lm_core/hypotheses/LMHYP-0033.json")
SOURCE_PATHS = (
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/__init__.py",
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/model.py",
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/run.py",
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/source_contract_check.py",
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/README.md",
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/tests/__init__.py",
    "experiments/lm_core/nursery_plm_contrast_convergence_v1/tests/test_contrast_convergence.py",
)


def stable_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def source_manifest() -> dict[str, str]:
    result: dict[str, str] = {}
    for relative in SOURCE_PATHS:
        path = ROOT / relative
        require(path.is_file(), f"reviewed source path absent: {relative}")
        result[relative] = sha256_file(path)
    return result


def combine_stream_digests(digests: list[str]) -> str:
    digest = hashlib.sha256()
    for value in digests:
        require(len(value) == 64, "stream digest shape drift")
        digest.update(bytes.fromhex(value))
    return digest.hexdigest()


def aggregate_role_gates(cells: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        role: {
            gate: all(bool(cell["gates"][role][gate]) for cell in cells)
            for gate in ("all", "free", "sampling", "signed")
        }
        for role in ROLES
    }


def aggregate_arms(cells: list[dict[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    scalar_keys = (
        "initial_target_error_mean",
        "phase_lock_mean",
        "terminal_contraction_ratio_mean",
        "terminal_target_error_mean",
        "window_contraction_ratio_mean",
        "window_target_error_mean",
    )
    for arm in ARMS:
        rows = [cell["contraction"][arm] for cell in cells]
        evaluated = [row for row in rows if row["basin_evaluated"]]
        aggregate: dict[str, Any] = {
            "basin_evaluated_all_cells": all(row["basin_evaluated"] for row in rows),
            "cell_count": len(rows),
            "global_pass": all(bool(row["passed"]) for row in rows),
        }
        if evaluated:
            aggregate["means"] = {
                key: float(np.mean([row[key] for row in evaluated]))
                for key in scalar_keys
            }
        else:
            aggregate["means"] = None
        if arm == "sparse_stationary_oracle":
            oracle_rows = [cell["oracles"]["sparse_stationary_oracle"] for cell in cells]
        elif arm == "dense_stationary_oracle":
            oracle_rows = [cell["oracles"]["dense_stationary_oracle"] for cell in cells]
        else:
            oracle_rows = []
        if oracle_rows:
            aggregate.update(
                {
                    "affine_range_all_cells": all(
                        bool(row["affine_range_feasible"]) for row in oracle_rows
                    ),
                    "feasible_all_cells": all(
                        bool(row["fixed_sphere_feasible"]) for row in oracle_rows
                    ),
                    "norm_feasible_all_cells": all(
                        bool(row["norm_feasible"]) for row in oracle_rows
                    ),
                }
            )
        else:
            aggregate.update(
                {
                    "affine_range_all_cells": True,
                    "feasible_all_cells": True,
                    "norm_feasible_all_cells": True,
                }
            )
        result[arm] = aggregate
    return result


def build_cell(
    seed: int,
    association: int,
    carrier: Any,
    custody: Any,
    contrasts: dict[str, np.ndarray],
    stream_digests: list[str],
    sources: np.ndarray,
    targets: np.ndarray,
) -> dict[str, Any]:
    ensemble, means = summarize_cell_ensemble(
        contrasts, custody, association, chains=CHAINS
    )
    gates = role_gates(ensemble)
    target = joint_state(sources[association], targets[association])
    all_mean = np.zeros(len(custody.upper_i), dtype=np.float64)
    all_mean[custody.role_columns["ALL"]] = means["LL/ALL"]
    nonss_update, nonss_vector = normalized_update(all_mean, custody, "NONSS")
    minus_update, minus_vector = normalized_update(-all_mean, custody, "NONSS")
    all_update, all_vector = normalized_update(all_mean, custody, "ALL")
    require(
        abs(float(np.linalg.norm(nonss_vector)) - RHO) <= 1e-12,
        "NONSS update norm mismatch",
    )
    require(
        abs(float(np.linalg.norm(all_vector)) - RHO) <= 1e-12,
        "ALL update norm mismatch",
    )
    require(
        np.array_equal(minus_vector, -nonss_vector)
        and np.array_equal(minus_update, -nonss_update),
        "independently normalized EP +/- arms are not exact negatives",
    )

    zero = np.zeros((N, N), dtype=np.float64)
    ep_metrics = {
        "unwritten": update_metrics(
            target, carrier.coupling, zero, complete_graph_mask()
        ),
        "ep_nonss_plus": update_metrics(
            target,
            carrier.coupling,
            nonss_update,
            custody.role_masks["NONSS"],
        ),
        "ep_nonss_minus": update_metrics(
            target,
            carrier.coupling,
            minus_update,
            custody.role_masks["NONSS"],
        ),
        "ep_all_plus": update_metrics(
            target, carrier.coupling, all_update, custody.role_masks["ALL"]
        ),
    }
    separation = (
        ep_metrics["ep_nonss_minus"]["energy_delta"]
        - ep_metrics["ep_nonss_plus"]["energy_delta"]
    )
    sign_gate = bool(
        ep_metrics["ep_nonss_plus"]["energy_delta"] < 0.0
        and ep_metrics["ep_nonss_minus"]["energy_delta"] > 0.0
        and separation >= 0.25
    )

    sparse_oracle = stationarity_oracle(
        target,
        carrier.coupling,
        custody.role_masks["NONSS"],
    )
    dense_oracle = stationarity_oracle(
        target,
        carrier.coupling,
        complete_graph_mask(),
        dense_all_pair=True,
    )
    arm_updates: dict[str, np.ndarray | None] = {
        "unwritten": zero,
        "ep_nonss_plus": nonss_update,
        "ep_nonss_minus": minus_update,
        "ep_all_plus": all_update,
        "sparse_stationary_oracle": sparse_oracle.update,
        "dense_stationary_oracle": dense_oracle.update,
    }
    oracles = {
        "sparse_stationary_oracle": dict(sparse_oracle.evidence),
        "dense_stationary_oracle": dict(dense_oracle.evidence),
    }

    contraction: dict[str, Any] = {}
    for arm in ARMS:
        update = arm_updates[arm]
        if update is None:
            contraction[arm] = {
                "basin_evaluated": False,
                "passed": False,
                "reason": oracles[arm]["infeasibility_reason"],
            }
            continue
        metrics = contraction_assay(
            seed,
            association,
            target,
            carrier.coupling + update,
        )
        metrics["basin_evaluated"] = True
        metrics["reason"] = None
        metrics["target_drift_rms"] = float(
            np.sqrt(np.mean(base_drift(target, carrier.coupling + update) ** 2))
        )
        if arm in ep_metrics:
            metrics["tangent_hessian_min_eigenvalue"] = ep_metrics[arm][
                "tangent_hessian_min_eigenvalue"
            ]
        else:
            metrics["tangent_hessian_min_eigenvalue"] = oracles[arm][
                "selected_metrics"
            ]["tangent_hessian_min_eigenvalue"]
        contraction[arm] = metrics
    unwritten = contraction["unwritten"]
    for arm in ARMS:
        row = contraction[arm]
        if not row["basin_evaluated"]:
            continue
        gate = contraction_gate(row, unwritten)
        row["gate"] = gate
        row["passed"] = all(gate.values())

    start = association * CHAINS
    cell_streams = stream_digests[start : start + CHAINS]
    return {
        "association": association,
        "contraction": contraction,
        "edge_role_counts": custody.counts(),
        "ensemble": ensemble,
        "ep_updates": {
            **ep_metrics,
            "energy_sign_separation": separation,
            "nonss_vector_digest_sha256": digest_float64(nonss_vector),
            "sign_gate": sign_gate,
        },
        "gates": gates,
        "oracles": oracles,
        "seed": seed,
        "stream_digest_sha256": combine_stream_digests(cell_streams),
    }


def base_drift(theta: np.ndarray, coupling: np.ndarray) -> np.ndarray:
    # A narrow indirection keeps the runner's aggregate scoring visibly tied to
    # the exact dynamics implementation used by the oracle.
    from experiments.lm_core.nursery_npd_capacity_surface_v1.model import drift

    return drift(theta, coupling)


def run_diagnostic() -> dict[str, Any]:
    started = time.monotonic()
    cells: list[dict[str, Any]] = []
    stream_uniqueness = True
    for seed in SEEDS:
        carrier = build_carrier(seed)
        custody = edge_custody(carrier.edge_mask)
        contrasts, stream_digests = contrast_ensemble(seed, carrier)
        require(set(contrasts) == set(CONFIGURATIONS), "configuration census drift")
        require(len(stream_digests) == ASSOCIATIONS * CHAINS, "stream census drift")
        stream_uniqueness &= len(set(stream_digests)) == len(stream_digests)
        sources, targets = balanced_codes(seed)
        for association in range(ASSOCIATIONS):
            cells.append(
                build_cell(
                    seed,
                    association,
                    carrier,
                    custody,
                    contrasts,
                    stream_digests,
                    sources,
                    targets,
                )
            )
        del contrasts
        gc.collect()
        print(json.dumps({"completed_seed": seed, "cells": len(cells)}, sort_keys=True), flush=True)
    require(len(cells) == len(SEEDS) * ASSOCIATIONS, "cell census drift")
    identities = {(row["seed"], row["association"]) for row in cells}
    expected = {(seed, association) for seed in SEEDS for association in range(ASSOCIATIONS)}
    require(identities == expected, "cell identity census drift")
    gates = {
        "by_role": aggregate_role_gates(cells),
        "sign_all_cells": all(bool(cell["ep_updates"]["sign_gate"]) for cell in cells),
    }
    arms = aggregate_arms(cells)
    dense_affine_valid = arms["dense_stationary_oracle"]["affine_range_all_cells"]
    result: dict[str, Any] = {
        "arms": arms,
        "cells": cells,
        "claim_ceiling": (
            "Credit-false finite two-seed/four-association 32-oscillator mechanism "
            "localization only; no storage-capacity, NPD, topology-invariance, growth, "
            "Nursery, Living Mind, biological-memory, scientific, architectural, or "
            "capability credit."
        ),
        "configuration": {
            "associations": list(range(ASSOCIATIONS)),
            "beta": BETA,
            "chains": CHAINS,
            "clamp_strength": CLAMP_STRENGTH,
            "collection_steps": COLLECTION_STEPS,
            "configurations": {
                key: {"free_burn": value[0], "signed_burn": value[1]}
                for key, value in CONFIGURATIONS.items()
            },
            "dt": DT,
            "free_burns": list(FREE_BURNS),
            "nudge": NUDGE,
            "rho": RHO,
            "sample_count": SAMPLE_COUNT,
            "sample_stride": SAMPLE_STRIDE,
            "seeds": list(SEEDS),
            "signed_burns": list(SIGNED_BURNS),
        },
        "custody": {
            "design_path": DESIGN_RELATIVE.as_posix(),
            "design_sha256": sha256_file(ROOT / DESIGN_RELATIVE),
            "hypothesis_path": HYPOTHESIS_RELATIVE.as_posix(),
            "hypothesis_sha256": sha256_file(ROOT / HYPOTHESIS_RELATIVE),
            "source_sha256": source_manifest(),
            "stream_purpose_unique": stream_uniqueness,
        },
        "elapsed_seconds": time.monotonic() - started,
        "experiment_id": "NURSERY_PLM_CONTRAST_CONVERGENCE_V1",
        "gates": gates,
        "schema": "nursery-plm-contrast-convergence-v1-diagnostic-v1",
        "scientific_credit": False,
        "status": "diagnostic_complete",
        "validity_passed": bool(stream_uniqueness and dense_affine_valid),
    }
    require(all_finite(result), "nonfinite aggregate evidence")
    terminal, secondary = classifier(result)
    result["secondary_token"] = secondary
    result["terminal_token"] = terminal
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, default=TIMEOUT_SECONDS)
    args = parser.parse_args()
    require(
        args.timeout_seconds == TIMEOUT_SECONDS,
        "timeout must equal frozen 180-second ceiling",
    )
    require(not args.out.exists(), "result path already exists")
    require(args.out.parent.is_dir(), "result parent directory absent")
    old_handler = signal.signal(
        signal.SIGALRM,
        lambda *_: (_ for _ in ()).throw(TimeoutError("contrast diagnostic timeout")),
    )
    signal.alarm(args.timeout_seconds)
    try:
        result = run_diagnostic()
        raw = stable_bytes(result)
        require(len(raw) <= RESULT_LIMIT_BYTES, "compact result exceeds 512 KiB")
        descriptor = os.open(args.out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
            os.fchmod(handle.fileno(), 0o444)
        print(
            json.dumps(
                {
                    "bytes": len(raw),
                    "output": str(args.out),
                    "terminal_token": result["terminal_token"],
                },
                sort_keys=True,
            ),
            flush=True,
        )
        return 0
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)


if __name__ == "__main__":
    raise SystemExit(main())
