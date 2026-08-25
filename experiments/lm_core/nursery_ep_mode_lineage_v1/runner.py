#!/usr/bin/env python3
"""Creditless compact qualification runner for Nursery EP Mode Lineage V1."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import signal
import stat
import sys
import time
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from model import (
    FORWARD,
    LABELS,
    ModeLineageError,
    base_groups,
    codebook,
    exact_reciprocity,
    fingerprint_distance,
    merge_carrier,
    query,
    require,
    scrambled_carrier,
    split_carrier,
    train_association,
)


EXPERIMENT_ID = "NURSERY_EP_MODE_LINEAGE_V1"
PREREG_PATH = HERE / "preregistration.json"


def stable_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def matrix_record(coupling: np.ndarray, groups: Sequence[Sequence[int]], stage: str) -> dict[str, Any]:
    matrix = np.asarray(coupling, dtype="<f8")
    raw = matrix.tobytes(order="C")
    return {
        "coupling_base64": base64.b64encode(raw).decode("ascii"),
        "coupling_sha256": sha256_bytes(raw),
        "groups": [list(group) for group in groups],
        "shape": list(matrix.shape),
        "stage": stage,
    }


def load_matrix_record(record: Mapping[str, Any]) -> tuple[np.ndarray, tuple[tuple[int, ...], ...]]:
    shape = tuple(record["shape"])
    raw = base64.b64decode(record["coupling_base64"], validate=True)
    require(sha256_bytes(raw) == record["coupling_sha256"], "checkpoint matrix digest drift")
    matrix = np.frombuffer(raw, dtype="<f8").reshape(shape).copy()
    groups = tuple(tuple(int(member) for member in group) for group in record["groups"])
    require(exact_reciprocity(matrix), "checkpoint coupling is not reciprocal")
    return matrix, groups


def atomic_closed_json(path: Path, value: Mapping[str, Any]) -> None:
    raw = stable_bytes(value)
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(descriptor, "wb", closefd=True) as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())


def evaluate(
    coupling: np.ndarray,
    *,
    groups: Sequence[Sequence[int]],
    acquired: Sequence[int],
    codes: np.ndarray,
    master_seed: int,
    prereg: Mapping[str, Any],
) -> dict[str, Any]:
    execution = prereg["execution"]
    rows: dict[str, Any] = {}
    for source in acquired:
        results = [
            query(
                coupling,
                groups=groups,
                source=source,
                codes=codes,
                master_seed=master_seed,
                replicate=replicate,
                cue_steps=execution["cue_steps"],
                release_steps=execution["release_steps"],
                release_sample_count=execution["release_sample_count"],
                release_sample_stride=execution["release_sample_stride"],
            )
            for replicate in range(execution["query_replicates"])
        ]
        correct = sum(result.decoded == FORWARD[source] for result in results)
        mean_fingerprint = np.asarray([result.fingerprint for result in results]).mean(axis=0)
        rows[str(source)] = {
            "correct": correct,
            "decoded": [result.decoded for result in results],
            "fidelity": correct / len(results),
            "mean_fingerprint": [float(value) for value in mean_fingerprint],
            "mean_margin": float(np.mean([result.margin for result in results])),
            "mean_phase_lock_score": float(np.mean([result.phase_lock_score for result in results])),
            "total": len(results),
        }
    correct = sum(row["correct"] for row in rows.values())
    total = sum(row["total"] for row in rows.values())
    return {
        "by_source": rows,
        "correct": correct,
        "fidelity": correct / total,
        "mean_phase_lock_score": float(np.mean([row["mean_phase_lock_score"] for row in rows.values()])),
        "total": total,
    }


def run_unit(master_seed: int, prereg: Mapping[str, Any], unit_dir: Path) -> dict[str, Any]:
    execution = prereg["execution"]
    codes = codebook(master_seed)
    coupling = np.zeros((32, 32), dtype=np.float64)
    groups = base_groups()
    acquired: list[int] = []
    stages: list[dict[str, Any]] = []
    initial_no_write = evaluate(
        coupling,
        groups=groups,
        acquired=LABELS,
        codes=codes,
        master_seed=master_seed,
        prereg=prereg,
    )
    before_abort = matrix_record(coupling, groups, "before-injected-abort")
    aborted_proposal = train_association(
        coupling,
        groups=groups,
        source=execution["transaction_order"][0],
        target=FORWARD[execution["transaction_order"][0]],
        codes=codes,
        master_seed=master_seed,
        stage="injected-abort",
        passes=1,
        conflict_protection_strength=prereg["learning"]["conflict_protection_strength"],
    )
    require(not np.array_equal(aborted_proposal, coupling), "injected abort proposal made no change")
    after_abort = matrix_record(coupling, groups, "after-injected-abort")
    require(before_abort["coupling_sha256"] == after_abort["coupling_sha256"], "abort changed carrier")

    pre_growth: dict[str, Any] | None = None
    post_growth: dict[str, Any] | None = None
    split_nodes: tuple[int, ...] = ()
    first_fidelity: dict[int, float] = {}
    for ordinal, source in enumerate(execution["transaction_order"]):
        coupling = train_association(
            coupling,
            groups=groups,
            source=source,
            target=FORWARD[source],
            codes=codes,
            master_seed=master_seed,
            stage=f"write-{ordinal}",
            passes=prereg["learning"]["passes_per_association"],
            conflict_protection_strength=prereg["learning"]["conflict_protection_strength"],
            innovation_base_size=(
                32
                if len(coupling) > 32
                and prereg["learning"]["post_growth_protected_innovation_enabled"]
                else None
            ),
            base_update_scale=prereg["learning"]["post_growth_base_update_scale"],
        )
        acquired.append(source)
        stage_eval = evaluate(
            coupling,
            groups=groups,
            acquired=acquired,
            codes=codes,
            master_seed=master_seed,
            prereg=prereg,
        )
        first_fidelity.setdefault(source, stage_eval["by_source"][str(source)]["fidelity"])
        stages.append({"event": "write", "ordinal": ordinal, "source": source, "evaluation": stage_eval})
        if ordinal == execution["growth_after_write_ordinal"]:
            pre_growth = stage_eval
            coupling, groups, split_nodes = split_carrier(
                coupling,
                count=execution["split_count"],
                sibling_coupling=execution["sibling_coupling"],
            )
            post_growth = evaluate(
                coupling,
                groups=groups,
                acquired=acquired,
                codes=codes,
                master_seed=master_seed,
                prereg=prereg,
            )
            stages.append({"event": "split", "split_nodes": list(split_nodes), "evaluation": post_growth})
    require(pre_growth is not None and post_growth is not None, "growth boundary was not reached")
    before_merge = evaluate(
        coupling,
        groups=groups,
        acquired=acquired,
        codes=codes,
        master_seed=master_seed,
        prereg=prereg,
    )
    merged = merge_carrier(coupling, groups)
    merged_groups = base_groups()
    post_merge = evaluate(
        merged,
        groups=merged_groups,
        acquired=acquired,
        codes=codes,
        master_seed=master_seed,
        prereg=prereg,
    )

    checkpoint = matrix_record(merged, merged_groups, "post-merge")
    checkpoint_path = unit_dir / "checkpoint.json"
    atomic_closed_json(checkpoint_path, checkpoint)
    restarted_record = json.loads(checkpoint_path.read_text())
    restarted, restarted_groups = load_matrix_record(restarted_record)
    restart_eval = evaluate(
        restarted,
        groups=restarted_groups,
        acquired=acquired,
        codes=codes,
        master_seed=master_seed,
        prereg=prereg,
    )
    restart_exact = stable_bytes(restart_eval) == stable_bytes(post_merge)

    scrambled = scrambled_carrier(merged, master_seed)
    scramble_eval = evaluate(
        scrambled,
        groups=merged_groups,
        acquired=acquired,
        codes=codes,
        master_seed=master_seed,
        prereg=prereg,
    )

    growth_distances = {
        source: fingerprint_distance(
            pre_growth["by_source"][str(source)]["mean_fingerprint"],
            post_growth["by_source"][str(source)]["mean_fingerprint"],
        )
        for source in execution["transaction_order"][: execution["growth_after_write_ordinal"] + 1]
    }
    merge_distances = {
        source: fingerprint_distance(
            before_merge["by_source"][str(source)]["mean_fingerprint"],
            post_merge["by_source"][str(source)]["mean_fingerprint"],
        )
        for source in acquired
    }
    final_fidelity = {source: post_merge["by_source"][str(source)]["fidelity"] for source in acquired}
    prior_drops = {source: first_fidelity[source] - final_fidelity[source] for source in acquired}
    return {
        "abort_checkpoint_exact": True,
        "final": post_merge,
        "first_fidelity": first_fidelity,
        "growth_fingerprint_distance": growth_distances,
        "maximum_prior_fidelity_drop": max(prior_drops.values()),
        "merge_fingerprint_distance": merge_distances,
        "no_write": initial_no_write,
        "post_growth": post_growth,
        "post_merge": post_merge,
        "pre_growth": pre_growth,
        "restart_answers_exact": restart_exact,
        "scramble": scramble_eval,
        "split_nodes": list(split_nodes),
        "stages": stages,
    }


def summarize(units: Sequence[Mapping[str, Any]], prereg: Mapping[str, Any]) -> dict[str, Any]:
    endpoints = prereg["primary_endpoints"]
    pooled = lambda key: sum(unit[key]["correct"] for unit in units) / sum(unit[key]["total"] for unit in units)
    metrics = {
        "final_pooled_fidelity": pooled("final"),
        "maximum_prior_fidelity_drop": max(float(unit["maximum_prior_fidelity_drop"]) for unit in units),
        "maximum_growth_fingerprint_distance": max(
            float(value) for unit in units for value in unit["growth_fingerprint_distance"].values()
        ),
        "maximum_merge_fingerprint_distance": max(
            float(value) for unit in units for value in unit["merge_fingerprint_distance"].values()
        ),
        "mean_release_phase_lock_score": float(np.mean([unit["final"]["mean_phase_lock_score"] for unit in units])),
        "no_write_pooled_fidelity": pooled("no_write"),
        "post_growth_pooled_fidelity": pooled("post_growth"),
        "post_merge_pooled_fidelity": pooled("post_merge"),
        "restart_answers_exact": all(unit["restart_answers_exact"] for unit in units),
        "scramble_pooled_fidelity": pooled("scramble"),
    }
    predicates = {
        "final_recall": metrics["final_pooled_fidelity"] >= endpoints["final_pooled_fidelity_min"],
        "growth_recall": metrics["post_growth_pooled_fidelity"] >= endpoints["post_growth_pooled_fidelity_min"],
        "interference_bound": metrics["maximum_prior_fidelity_drop"] <= endpoints["maximum_prior_fidelity_drop"],
        "lineage_growth": metrics["maximum_growth_fingerprint_distance"] <= endpoints["mode_lineage_fingerprint_distance_max"],
        "lineage_merge": metrics["maximum_merge_fingerprint_distance"] <= endpoints["mode_lineage_fingerprint_distance_max"],
        "merge_recall": metrics["post_merge_pooled_fidelity"] >= endpoints["post_merge_pooled_fidelity_min"],
        "no_write_null": metrics["no_write_pooled_fidelity"] <= endpoints["no_write_pooled_fidelity_max"],
        "phase_lock": metrics["mean_release_phase_lock_score"] >= endpoints["release_phase_lock_score_min"],
        "restart_exact": metrics["restart_answers_exact"],
        "scramble_destructive": metrics["scramble_pooled_fidelity"] < metrics["final_pooled_fidelity"],
    }
    return {"metrics": metrics, "passed": all(predicates.values()), "predicates": predicates}


def inventory(root: Path) -> tuple[int, int]:
    files = [path for path in root.rglob("*") if path.is_file()]
    for path in files:
        info = path.stat(follow_symlinks=False)
        require(not path.is_symlink() and stat.S_ISREG(info.st_mode), "output contains special file")
    return len(files), sum(path.stat(follow_symlinks=False).st_size for path in files)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--mode", choices=("qualification",), default="qualification")
    args = parser.parse_args()
    require(args.out_dir.is_absolute(), "qualification output must be outside-repository absolute path")
    require(not args.out_dir.exists(), "output directory already exists")
    prereg = json.loads(PREREG_PATH.read_text())
    require(prereg["experiment_id"] == EXPERIMENT_ID, "preregistration identity drift")
    require(sys.version_info[:3] == (3, 12, 11), "exact CPython 3.12.11 required")
    require(np.__version__ == "2.2.6", "exact NumPy 2.2.6 required")
    args.out_dir.mkdir(parents=True)
    started = time.monotonic()

    def timeout(_signum: int, _frame: Any) -> None:
        raise TimeoutError("qualification exceeded the 15-minute phase ceiling")

    old_handler = signal.signal(signal.SIGALRM, timeout)
    signal.alarm(prereg["execution"]["phase_timeout_seconds"])
    try:
        units = []
        for index, seed in enumerate(prereg["execution"]["master_seeds"]):
            unit_dir = args.out_dir / f"unit-{index}"
            unit_dir.mkdir()
            units.append(run_unit(seed, prereg, unit_dir))
        summary = summarize(units, prereg)
        result = {
            "claim_ceiling": prereg["claim_ceiling"],
            "experiment_id": EXPERIMENT_ID,
            "governed": False,
            "preregistration_sha256": sha256_file(PREREG_PATH),
            "runtime": {"numpy": np.__version__, "python": list(sys.version_info[:3])},
            "schema": "nursery-ep-mode-lineage-v1-qualification-result-v1",
            "scientific_credit": False,
            "status": "qualification_pass" if summary["passed"] else "qualification_negative",
            "summary": summary,
            "terminal_token": "QUALIFICATION-PASS" if summary["passed"] else "QUALIFICATION-NEGATIVE",
            "units": units,
            "wall_seconds": time.monotonic() - started,
        }
        atomic_closed_json(args.out_dir / "result.json", result)
        files, size = inventory(args.out_dir)
        require(files <= prereg["storage"]["output_files_max"], "output file ceiling exceeded")
        require(size <= prereg["storage"]["output_bytes_max"], "output byte ceiling exceeded")
        atomic_closed_json(
            args.out_dir / "COMPLETE.json",
            {
                "files_before_complete": files,
                "result_sha256": sha256_file(args.out_dir / "result.json"),
                "schema": "nursery-ep-mode-lineage-v1-qualification-complete-v1",
                "terminal_token": result["terminal_token"],
            },
        )
        print(json.dumps({"metrics": summary["metrics"], "passed": summary["passed"]}, sort_keys=True))
        return 0 if summary["passed"] else 1
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ModeLineageError, TimeoutError) as exc:
        print(f"MODE-LINEAGE-QUALIFICATION-ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
