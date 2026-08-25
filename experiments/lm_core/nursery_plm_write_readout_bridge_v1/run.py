#!/usr/bin/env python3
"""Run the frozen registered write/readout bridge and emit one compact aggregate."""

from __future__ import annotations

import argparse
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

from experiments.lm_core.nursery_plm_write_readout_bridge_v1.model import (
    ASSOCIATIONS,
    CODE_GEOMETRIES,
    DIRECTIONS,
    SUPPORTS,
    build_support,
    centroid_decode,
    circular_centroid,
    classify,
    code_pair,
    contrast_settling_cosine,
    drift_rms,
    fidelity,
    joint_state,
    kuramoto_energy,
    mean,
    planted_trial,
    relational_error,
    relational_vector,
    require,
    rng_for,
    source_trial,
    template_record,
    train_one,
    wrap,
)


SEEDS = (2026082521, 2026082522)
PLANTED_REPLICATES = 12
QUERY_REPLICATES = 12


def stable_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def decoder_sentinel() -> dict[str, Any]:
    rows: dict[str, Any] = {}
    all_correct = True
    minimum_margin = float("inf")
    for geometry in CODE_GEOMETRIES:
        correct = 0
        total = 0
        margins: list[float] = []
        for seed in SEEDS:
            _, targets = code_pair(seed, geometry)
            for association in range(ASSOCIATIONS):
                for rotation_index in range(16):
                    rotation = 2.0 * np.pi * rotation_index / 16.0
                    noise = rng_for(
                        seed,
                        f"decoder/{geometry}/association={association}/rotation={rotation_index}",
                    ).standard_normal(16)
                    state = np.concatenate((np.zeros(16), wrap(targets[association] + rotation + 0.10 * noise)))
                    record = template_record(state, targets, association)
                    correct += int(record["correct"])
                    total += 1
                    margins.append(float(record["margin"]))
        rows[geometry] = {
            "correct": correct,
            "minimum_margin": min(margins),
            "total": total,
        }
        all_correct &= correct == total
        minimum_margin = min(minimum_margin, min(margins))
    return {"by_geometry": rows, "minimum_margin": minimum_margin, "passed": all_correct and minimum_margin >= 0.20}


def summarize_direction(
    sources: np.ndarray,
    targets: np.ndarray,
    support: Any,
    *,
    seed: int,
    geometry: str,
    direction: str,
) -> dict[str, Any]:
    cells: list[dict[str, Any]] = []
    for association in range(ASSOCIATIONS):
        target = joint_state(sources[association], targets[association])
        residual = train_one(
            support,
            sources[association],
            targets[association],
            master_seed=seed,
            geometry=geometry,
            association=association,
            direction=direction,
        )
        written = support.coupling + residual
        planted_written = [
            planted_trial(
                written,
                target,
                master_seed=seed,
                geometry=geometry,
                association=association,
                replicate=replicate,
            )
            for replicate in range(PLANTED_REPLICATES)
        ]
        planted_unwritten = [
            planted_trial(
                support.coupling,
                target,
                master_seed=seed,
                geometry=geometry,
                association=association,
                replicate=replicate,
            )
            for replicate in range(PLANTED_REPLICATES)
        ]
        ordinary = [
            source_trial(
                written,
                sources[association],
                master_seed=seed,
                geometry=geometry,
                association=association,
                replicate=replicate,
                perturbed=False,
            )
            for replicate in range(QUERY_REPLICATES)
        ]
        perturbed = [
            source_trial(
                written,
                sources[association],
                master_seed=seed,
                geometry=geometry,
                association=association,
                replicate=replicate,
                perturbed=True,
            )
            for replicate in range(QUERY_REPLICATES)
        ]
        upper = np.triu_indices(32, 1)
        energy_before = kuramoto_energy(target, support.coupling)
        energy_after = kuramoto_energy(target, written)
        drift_before = drift_rms(target, support.coupling)
        drift_after = drift_rms(target, written)
        cells.append(
            {
                "association": association,
                "drift_after": drift_after,
                "drift_before": drift_before,
                "drift_delta": drift_after - drift_before,
                "energy_after": energy_after,
                "energy_before": energy_before,
                "energy_delta": energy_after - energy_before,
                "ordinary": ordinary,
                "perturbed": perturbed,
                "planted_unwritten": planted_unwritten,
                "planted_written": planted_written,
                "residual_rms": float(np.sqrt(np.mean(residual[upper] ** 2))),
                "support_exact": bool(
                    np.array_equal(residual, residual.T)
                    and not np.any(residual[~support.edge_mask])
                ),
                "target": target,
                "written": written,
            }
        )

    full_centroids = [
        circular_centroid(relational_vector(row.terminal, False) for row in cell["planted_written"][:6])
        for cell in cells
    ]
    output_centroids = [
        circular_centroid(relational_vector(row.terminal, True) for row in cell["planted_written"][:6])
        for cell in cells
    ]

    planted_templates: list[dict[str, Any]] = []
    planted_full: list[dict[str, Any]] = []
    planted_output: list[dict[str, Any]] = []
    cue_output: list[dict[str, Any]] = []
    washout_output: list[dict[str, Any]] = []
    terminal_output: list[dict[str, Any]] = []
    terminal_full: list[dict[str, Any]] = []
    perturbed_terminal_output: list[dict[str, Any]] = []
    cue_templates: list[dict[str, Any]] = []
    washout_templates: list[dict[str, Any]] = []
    terminal_templates: list[dict[str, Any]] = []
    perturbed_terminal_templates: list[dict[str, Any]] = []
    cyclic_correct = 0
    planted_initial_errors: list[float] = []
    planted_errors: list[float] = []
    unwritten_errors: list[float] = []
    planted_locks: list[float] = []
    planted_terminal_forces: list[float] = []
    by_association: list[dict[str, Any]] = []
    for cell in cells:
        association = int(cell["association"])
        target = cell["target"]
        for row in cell["planted_written"]:
            planted_initial_errors.append(relational_error(row.initial, target))
            planted_errors.append(relational_error(row.terminal, target))
            planted_locks.append(row.phase_lock)
            planted_terminal_forces.append(drift_rms(row.terminal, cell["written"]))
        for row in cell["planted_unwritten"]:
            unwritten_errors.append(relational_error(row.terminal, target))
        for row in cell["planted_written"][6:]:
            planted_templates.append(template_record(row.terminal, targets, association))
            winner, margin = centroid_decode(relational_vector(row.terminal, False), full_centroids)
            planted_full.append({"correct": winner == association, "margin": margin})
            winner, margin = centroid_decode(relational_vector(row.terminal, True), output_centroids)
            planted_output.append({"correct": winner == association, "margin": margin})
        for row in cell["ordinary"]:
            winner, margin = centroid_decode(relational_vector(row.cue, True), output_centroids)
            cue_output.append({"correct": winner == association, "margin": margin})
            cue_templates.append(template_record(row.cue, targets, association))
            winner, margin = centroid_decode(relational_vector(row.washout, True), output_centroids)
            washout_output.append({"correct": winner == association, "margin": margin})
            washout_templates.append(template_record(row.washout, targets, association))
            winner, margin = centroid_decode(relational_vector(row.terminal, True), output_centroids)
            terminal_output.append({"correct": winner == association, "margin": margin})
            full_winner, full_margin = centroid_decode(relational_vector(row.terminal, False), full_centroids)
            terminal_full.append({"correct": full_winner == association, "margin": full_margin})
            cyclic_correct += int(winner == ((association + 1) % ASSOCIATIONS))
            terminal_templates.append(template_record(row.terminal, targets, association))
        for row in cell["perturbed"]:
            winner, margin = centroid_decode(relational_vector(row.terminal, True), output_centroids)
            perturbed_terminal_output.append({"correct": winner == association, "margin": margin})
            perturbed_terminal_templates.append(template_record(row.terminal, targets, association))
        association_templates = [
            template_record(row.terminal, targets, association)
            for row in cell["planted_written"][6:]
        ]
        by_association.append(
            {
                "association": association,
                "drift_after": cell["drift_after"],
                "drift_before": cell["drift_before"],
                "drift_delta": cell["drift_delta"],
                "energy_after": cell["energy_after"],
                "energy_before": cell["energy_before"],
                "energy_delta": cell["energy_delta"],
                "planted_initial_error": mean(
                    relational_error(row.initial, target) for row in cell["planted_written"]
                ),
                "planted_phase_lock": mean(row.phase_lock for row in cell["planted_written"]),
                "planted_template_fidelity": fidelity(association_templates),
                "planted_template_intended_score": mean(
                    row["intended_score"] for row in association_templates
                ),
                "planted_template_margin": mean(row["margin"] for row in association_templates),
                "planted_terminal_force_rms": mean(
                    drift_rms(row.terminal, cell["written"])
                    for row in cell["planted_written"]
                ),
                "planted_written_error": mean(
                    relational_error(row.terminal, target) for row in cell["planted_written"]
                ),
                "planted_unwritten_error": mean(
                    relational_error(row.terminal, target) for row in cell["planted_unwritten"]
                ),
                "residual_rms": cell["residual_rms"],
            }
        )
    unwritten_mean = mean(unwritten_errors)
    written_mean = mean(planted_errors)
    return {
        "by_association": by_association,
        "cue_output_centroid_fidelity": fidelity(cue_output),
        "cue_template_fidelity": fidelity(cue_templates),
        "cyclic_relabel_fidelity": cyclic_correct / len(terminal_output),
        "drift_after": mean(cell["drift_after"] for cell in cells),
        "drift_before": mean(cell["drift_before"] for cell in cells),
        "drift_delta": mean(cell["drift_delta"] for cell in cells),
        "energy_after": mean(cell["energy_after"] for cell in cells),
        "energy_before": mean(cell["energy_before"] for cell in cells),
        "energy_delta": mean(cell["energy_delta"] for cell in cells),
        "perturbed_terminal_output_centroid_fidelity": fidelity(perturbed_terminal_output),
        "perturbed_terminal_template_fidelity": fidelity(perturbed_terminal_templates),
        "planted_initial_error": mean(planted_initial_errors),
        "planted_error_advantage": (unwritten_mean - written_mean) / max(unwritten_mean, 1e-12),
        "planted_full_centroid_fidelity": fidelity(planted_full),
        "planted_output_centroid_fidelity": fidelity(planted_output),
        "planted_phase_lock": mean(planted_locks),
        "planted_terminal_force_rms": mean(planted_terminal_forces),
        "planted_template_fidelity": fidelity(planted_templates),
        "planted_template_intended_score": mean(row["intended_score"] for row in planted_templates),
        "planted_template_margin": mean(row["margin"] for row in planted_templates),
        "planted_unwritten_error": unwritten_mean,
        "planted_written_error": written_mean,
        "residual_rms": mean(cell["residual_rms"] for cell in cells),
        "support_exact": all(bool(cell["support_exact"]) for cell in cells),
        "terminal_full_centroid_fidelity": fidelity(terminal_full),
        "terminal_output_centroid_fidelity": fidelity(terminal_output),
        "terminal_template_fidelity": fidelity(terminal_templates),
        "washout_output_centroid_fidelity": fidelity(washout_output),
        "washout_template_fidelity": fidelity(washout_templates),
    }


def aggregate_groups(groups: list[dict[str, Any]], direction: str) -> dict[str, float]:
    rows = [row for row in groups if row["direction"] == direction]
    keys = [
        "cue_output_centroid_fidelity",
        "drift_delta",
        "energy_delta",
        "perturbed_terminal_output_centroid_fidelity",
        "planted_error_advantage",
        "planted_full_centroid_fidelity",
        "planted_output_centroid_fidelity",
        "planted_phase_lock",
        "planted_template_fidelity",
        "planted_unwritten_error",
        "planted_written_error",
        "terminal_full_centroid_fidelity",
        "terminal_output_centroid_fidelity",
        "terminal_template_fidelity",
        "washout_output_centroid_fidelity",
    ]
    result = {key: mean(row["metrics"][key] for row in rows) for key in keys}
    result["planted_error_advantage"] = (
        result["planted_unwritten_error"] - result["planted_written_error"]
    ) / max(result["planted_unwritten_error"], 1e-12)
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, default=540)
    args = parser.parse_args()
    require(args.timeout_seconds == 540, "timeout must equal frozen 540-second ceiling")
    require(not args.out.exists(), "result path already exists")
    old_handler = signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("bridge timeout")))
    signal.alarm(args.timeout_seconds)
    started = time.monotonic()
    try:
        sentinel = decoder_sentinel()
        groups: list[dict[str, Any]] = []
        settling: list[float] = []
        for seed in SEEDS:
            for geometry in CODE_GEOMETRIES:
                sources, targets = code_pair(seed, geometry)
                for support_name in SUPPORTS:
                    support = build_support(seed, support_name)
                    if geometry == "balanced_harmonic" and support_name == "deep_sparse":
                        settling.append(
                            contrast_settling_cosine(
                                support,
                                sources[0],
                                targets[0],
                                master_seed=seed,
                                geometry=geometry,
                                association=0,
                            )
                        )
                    for direction in DIRECTIONS:
                        metrics = summarize_direction(
                            sources,
                            targets,
                            support,
                            seed=seed,
                            geometry=geometry,
                            direction=direction,
                        )
                        groups.append(
                            {
                                "code_geometry": geometry,
                                "direction": direction,
                                "metrics": metrics,
                                "seed": seed,
                                "support": support_name,
                            }
                        )
                        print(
                            json.dumps(
                                {
                                    "direction": direction,
                                    "energy_delta": metrics["energy_delta"],
                                    "seed": seed,
                                    "support": support_name,
                                    "code_geometry": geometry,
                                },
                                sort_keys=True,
                            ),
                            flush=True,
                        )
        primary_rows = [
            row
            for row in groups
            if row["support"] == "deep_sparse" and row["code_geometry"] == "balanced_harmonic"
        ]
        primary = {
            "contrast_settling_cosine": min(settling),
            "contrast_settling_cosines": settling,
            "corrected": aggregate_groups(primary_rows, "ep_descent_positive"),
            "ep_energy_delta": mean(
                row["metrics"]["energy_delta"]
                for row in primary_rows
                if row["direction"] == "ep_descent_positive"
            ),
            "legacy_energy_delta": mean(
                row["metrics"]["energy_delta"]
                for row in primary_rows
                if row["direction"] == "legacy_negative"
            ),
        }
        result: dict[str, Any] = {
            "claim_ceiling": "Credit-false finite write/readout localization; no scientific, generic NPD, capacity, growth, Nursery, Living Mind, or capability credit.",
            "code_geometries": list(CODE_GEOMETRIES),
            "custody_passed": all(row["metrics"]["support_exact"] for row in groups),
            "decoder_sentinel": sentinel,
            "directions": list(DIRECTIONS),
            "elapsed_seconds": time.monotonic() - started,
            "experiment_id": "NURSERY_PLM_WRITE_READOUT_BRIDGE_V1",
            "groups": groups,
            "primary": primary,
            "schema": "nursery-plm-write-readout-bridge-v1-diagnostic-v1",
            "scientific_credit": False,
            "seeds": list(SEEDS),
            "supports": list(SUPPORTS),
        }
        terminal, secondary = classify(result)
        result["secondary_token"] = secondary
        result["status"] = "diagnostic_complete"
        result["terminal_token"] = terminal
        raw = stable_bytes(result)
        require(len(raw) <= 2_000_000, "compact result exceeds 2 MB")
        descriptor = os.open(args.out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        print(json.dumps({"bytes": len(raw), "output": str(args.out), "terminal_token": terminal}, sort_keys=True))
        return 0
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)


if __name__ == "__main__":
    raise SystemExit(main())
