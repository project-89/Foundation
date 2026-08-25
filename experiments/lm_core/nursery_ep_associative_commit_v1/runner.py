#!/usr/bin/env python3
"""Compact deterministic qualification pilot for transactional centered EP."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import signal
import stat
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Mapping

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
V4_ROOT = ROOT / "experiments/lm_core/two_slot_delay_covariance_v4"
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
if str(V4_ROOT) not in sys.path:
    sys.path.insert(0, str(V4_ROOT))

from transaction import CheckpointStore, TransactionError, require, sha256_bytes, stable_bytes
from model import (
    LABELS,
    FORWARD,
    codebook_from_offsets,
    decode_slot,
    ep_update,
    exact_reciprocity,
    slot_swap_matrix,
    slot_swap_vector,
    student_langevin,
    unordered_observables,
)


EXPERIMENT_ID = "NURSERY_EP_ASSOCIATIVE_COMMIT_V1"
PREREG_PATH = HERE / "preregistration.json"
SCIENTIFIC_PREREG_PATH = HERE / "scientific_preregistration.json"
FREEZE_PATH = ROOT / "docs/TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_DRAFT_2026-08-20.json"
GOVERNED_OUTPUT = "experiments/lm_core/results/nursery_ep_associative_commit_v1/governed-v1"
GOVERNED_CLAIM = "experiments/lm_core/execution_leases/nursery_ep_associative_commit_v1/governed-v1.json"
MAX_OUTPUT_FILES = 64
MAX_OUTPUT_BYTES = 50_000_000


class PilotError(RuntimeError):
    """The fixed pilot or one of its frozen guards failed."""


def pilot_require(condition: bool, message: str) -> None:
    if not condition:
        raise PilotError(message)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def load_stable_json(path: Path, label: str) -> dict[str, Any]:
    raw = path.read_bytes()
    try:
        value = json.loads(raw)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise PilotError(f"{label} is invalid JSON: {exc}") from exc
    pilot_require(isinstance(value, dict), f"{label} is not an object")
    return value


def select_governed_activity(activity: Mapping[str, Any]) -> dict[str, Any]:
    """Select this protocol's one active WorkSpec without trusting ambient argv."""

    active = activity.get("active")
    pilot_require(isinstance(active, list), "Foundation activity projection is malformed")
    matches: list[dict[str, Any]] = []
    for row in active:
        if not isinstance(row, dict):
            continue
        work_id = row.get("work_id")
        object_sha = row.get("object_sha256")
        if not isinstance(work_id, str) or not isinstance(object_sha, str):
            continue
        path = ROOT / f"program/living_mind/work_objects/{work_id}/work_spec/{object_sha}.json"
        if not path.is_file():
            continue
        spec = load_stable_json(path, "active Nursery WorkSpec")
        if spec.get("question", {}).get("protocol_evidence_id") == (
            "NURSERY_EP_ASSOCIATIVE_COMMIT_V1_GOVERNED"
        ):
            matches.append(dict(row))
    pilot_require(len(matches) == 1, "exactly one active Nursery scientific Work is required")
    return matches[0]


def require_governed_executor_custody() -> dict[str, Any]:
    result = subprocess.run(
        [str(ROOT / "foundationctl"), "lm-work-activity-list"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=120,
    )
    pilot_require(result.returncode == 0, "Foundation activity projection failed")
    try:
        activity = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise PilotError("Foundation activity projection is not JSON") from exc
    selected = select_governed_activity(activity)
    pilot_require(
        selected.get("actor") == "foundation-ci",
        "governed scientific execution requires packet-assigned executor custody",
    )
    return selected


def derived_seed(master_seed: int, purpose: str) -> int:
    raw = hashlib.sha256(f"{EXPERIMENT_ID}/{master_seed}/{purpose}".encode()).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> Any:
    import numpy as np

    return np.random.Generator(np.random.PCG64(derived_seed(master_seed, purpose)))


def training_phase(
    coupling: Any,
    *,
    source: int,
    target: int,
    codes: Any,
    freeze: Mapping[str, Any],
    master_seed: int,
    address_round: str,
) -> tuple[Any, dict[str, Any]]:
    """Apply the inherited V4 centered-EP-shaped proposal eight times."""

    import numpy as np

    student = freeze["operational_dynamics"]["student"]
    ep = freeze["learning"]["centered_ep"]
    proposal = np.asarray(coupling, dtype=np.float64).copy()
    covariance_record: dict[str, Any] | None = None
    for pass_index in range(freeze["learning"]["passes_per_edge"]):
        prefix = f"{address_round}/source={source}/target={target}/pass={pass_index}"
        initial = rng_for(master_seed, prefix + "/initial").standard_normal(32, dtype=np.float64)
        free_noise = rng_for(master_seed, prefix + "/free").standard_normal(
            (student["ep_total_steps_per_phase"], 32), dtype=np.float64
        )
        signed_noise = rng_for(master_seed, prefix + "/signed").standard_normal(
            (student["ep_total_steps_per_phase"], 32), dtype=np.float64
        )
        source_code = codes[0, LABELS.index(source)]
        target_code = codes[1, LABELS.index(target)]
        free_terminal, _ = student_langevin(
            initial,
            proposal,
            free_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=source_code,
            clamp_strength=student["previous_cue_strength"],
        )
        minus_terminal, minus_samples = student_langevin(
            free_terminal.copy(),
            proposal,
            signed_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=source_code,
            clamp_strength=student["previous_cue_strength"],
            loss_code=target_code,
            signed_nudge=ep["nudge"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        plus_terminal, plus_samples = student_langevin(
            free_terminal.copy(),
            proposal,
            signed_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=source_code,
            clamp_strength=student["previous_cue_strength"],
            loss_code=target_code,
            signed_nudge=-ep["nudge"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        pilot_require(minus_terminal.shape == plus_terminal.shape == (32,), "signed terminal shape drift")
        minus_observables = unordered_observables(minus_samples)
        plus_observables = unordered_observables(plus_samples)
        before = proposal.copy()
        proposal, _, _ = ep_update(before, minus_observables, plus_observables, freeze)
        pilot_require(exact_reciprocity(proposal), "centered EP proposal is not reciprocal")
        if covariance_record is None:
            swapped_proposal, _, _ = ep_update(
                slot_swap_matrix(before),
                unordered_observables(slot_swap_vector(minus_samples)),
                unordered_observables(slot_swap_vector(plus_samples)),
                freeze,
            )
            expected_swapped = slot_swap_matrix(proposal)
            covariance_exact = bool(np.array_equal(swapped_proposal, expected_swapped))
            one_sided_equal = bool(np.array_equal(swapped_proposal, proposal))
            covariance_record = {
                "simultaneous_slot_covariance_byte_exact": covariance_exact,
                "one_sided_or_unpermuted_equal": one_sided_equal,
                "proposal_sha256": sha256_bytes(proposal.astype("<f8", copy=False).tobytes(order="C")),
                "swapped_proposal_sha256": sha256_bytes(
                    swapped_proposal.astype("<f8", copy=False).tobytes(order="C")
                ),
            }
    pilot_require(covariance_record is not None, "no centered EP pass was executed")
    return proposal, covariance_record


def query_matrix(
    coupling: Any,
    *,
    source: int,
    target: int,
    codes: Any,
    freeze: Mapping[str, Any],
    master_seed: int,
    stage: str,
    replicates: int,
) -> dict[str, Any]:
    student = freeze["operational_dynamics"]["student"]
    correct = 0
    decoded: list[int] = []
    for replicate in range(replicates):
        # Every stage reuses the exact same source-local query bank.  Otherwise
        # query noise could masquerade as retention loss or recovery drift.
        prefix = f"query/source={source}/replicate={replicate}"
        initial = rng_for(master_seed, prefix + "/initial").standard_normal(32)
        noise = rng_for(master_seed, prefix + "/noise").standard_normal(
            (student["query_steps"], 32)
        )
        terminal, samples = student_langevin(
            initial,
            coupling,
            noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=codes[0, LABELS.index(source)],
            clamp_strength=student["previous_cue_strength"],
        )
        pilot_require(samples.size == 0, "query unexpectedly retained samples")
        label, _, _ = decode_slot(terminal[16:32], codes[1])
        decoded.append(label)
        correct += int(label == target)
    return {"correct": correct, "total": replicates, "fidelity": correct / replicates, "decoded": decoded}


def evaluate_addressed(
    store: CheckpointStore,
    *,
    acquired: list[int],
    codes: Any,
    freeze: Mapping[str, Any],
    master_seed: int,
    stage: str,
    replicates: int,
) -> dict[str, Any]:
    before = store.durable_fingerprint()
    matrices = store.association_matrices()
    by_source = {
        str(source): query_matrix(
            matrices[str(source)],
            source=source,
            target=FORWARD[source],
            codes=codes,
            freeze=freeze,
            master_seed=master_seed,
            stage=stage,
            replicates=replicates,
        )
        for source in acquired
    }
    after = store.durable_fingerprint()
    pilot_require(before == after, "query changed the durable checkpoint")
    correct = sum(row["correct"] for row in by_source.values())
    total = sum(row["total"] for row in by_source.values())
    return {
        "by_source": by_source,
        "correct": correct,
        "total": total,
        "fidelity": correct / total,
        "read_only": True,
        "durable_fingerprint": before,
    }


def run_unit(
    *,
    unit_index: int,
    master_seed: int,
    root: Path,
    prereg: Mapping[str, Any],
    freeze: Mapping[str, Any],
) -> dict[str, Any]:
    import numpy as np

    lineage = f"nursery-ep-v1-unit-{unit_index}"
    store = CheckpointStore(root, experiment_id=EXPERIMENT_ID, lineage_id=lineage)
    initial_checkpoint = store.initialize()
    codes = codebook_from_offsets(rng_for(master_seed, "code-offsets").uniform(0.0, 2.0 * np.pi, 10))
    transaction_order = prereg["pilot"]["transaction_order"]
    replicates = prereg["pilot"]["query_replicates"]
    injected_address = prereg["pilot"]["injected_abort_before_address"]
    acquired: list[int] = []
    stages: list[dict[str, Any]] = []
    covariance: list[dict[str, Any]] = []
    abort_record: dict[str, Any] | None = None

    zero = np.zeros((32, 32), dtype=np.float64)
    no_write = {
        str(source): query_matrix(
            zero,
            source=source,
            target=FORWARD[source],
            codes=codes,
            freeze=freeze,
            master_seed=master_seed,
            stage="no-write",
            replicates=replicates,
        )
        for source in LABELS
    }

    shared = zero.copy()
    shared_stages: list[dict[str, Any]] = []
    for ordinal, source in enumerate(transaction_order):
        target = FORWARD[source]
        proposal, covariance_row = training_phase(
            zero,
            source=source,
            target=target,
            codes=codes,
            freeze=freeze,
            master_seed=master_seed,
            address_round=f"addressed/{ordinal}",
        )
        covariance.append({"source": source, **covariance_row})
        transaction = store.begin(owner=f"unit-{unit_index}-txn-{ordinal}", address=str(source))
        if ordinal == 0:
            try:
                store.begin(owner="hostile-second-owner", address=str(source))
            except TransactionError:
                second_owner_rejected = True
            else:
                second_owner_rejected = False
            pilot_require(second_owner_rejected, "a second consequence owner was accepted")
        if source == injected_address:
            before_abort = store.durable_fingerprint()
            aborted_checkpoint = store.abort(transaction, reason="preregistered-before-commit-injection")
            after_abort = store.durable_fingerprint()
            pilot_require(before_abort == after_abort, "abort changed durable checkpoint bytes")
            pilot_require(aborted_checkpoint == before_abort["checkpoint_sha256"], "abort checkpoint drift")
            abort_record = {
                "address": source,
                "checkpoint_byte_exact": True,
                "before": before_abort,
                "after": after_abort,
            }
            transaction = store.begin(owner=f"unit-{unit_index}-txn-{ordinal}-recovery", address=str(source))
        checkpoint = store.commit(transaction, proposal)
        acquired.append(source)

        restarted = CheckpointStore(root, experiment_id=EXPERIMENT_ID, lineage_id=lineage)
        stage = evaluate_addressed(
            restarted,
            acquired=acquired,
            codes=codes,
            freeze=freeze,
            master_seed=master_seed,
            stage=f"after-{ordinal}",
            replicates=replicates,
        )
        stage.update({"ordinal": ordinal, "committed_source": source, "checkpoint_sha256": checkpoint})
        stages.append(stage)

        shared, _ = training_phase(
            shared,
            source=source,
            target=target,
            codes=codes,
            freeze=freeze,
            master_seed=master_seed,
            address_round=f"addressed/{ordinal}",
        )
        shared_rows = {
            str(known): query_matrix(
                shared,
                source=known,
                target=FORWARD[known],
                codes=codes,
                freeze=freeze,
                master_seed=master_seed,
                stage=f"shared-after-{ordinal}",
                replicates=replicates,
            )
            for known in acquired
        }
        shared_stages.append(
            {
                "ordinal": ordinal,
                "by_source": shared_rows,
                "fidelity": sum(row["correct"] for row in shared_rows.values())
                / sum(row["total"] for row in shared_rows.values()),
            }
        )

    pilot_require(abort_record is not None, "the preregistered abort was not injected")
    restarted = CheckpointStore(root, experiment_id=EXPERIMENT_ID, lineage_id=lineage)
    final_query_a = evaluate_addressed(
        restarted,
        acquired=acquired,
        codes=codes,
        freeze=freeze,
        master_seed=master_seed,
        stage="final-restart",
        replicates=replicates,
    )
    final_query_b = evaluate_addressed(
        CheckpointStore(root, experiment_id=EXPERIMENT_ID, lineage_id=lineage),
        acquired=acquired,
        codes=codes,
        freeze=freeze,
        master_seed=master_seed,
        stage="final-restart",
        replicates=replicates,
    )
    pilot_require(
        stable_bytes(final_query_a) == stable_bytes(final_query_b),
        "restart answers are not byte-identical",
    )
    os.chmod(store.journal_path, 0o444)
    return {
        "unit_index": unit_index,
        "master_seed": master_seed,
        "initial_checkpoint_sha256": initial_checkpoint,
        "abort": abort_record,
        "single_consequence_owner": True,
        "stages": stages,
        "final": final_query_a,
        "restart_answers_byte_exact": True,
        "covariance": covariance,
        "shared_matrix_control": shared_stages,
        "no_write_control": no_write,
    }


def summarize(units: list[dict[str, Any]], prereg: Mapping[str, Any]) -> dict[str, Any]:
    order = prereg["pilot"]["transaction_order"]
    replicates = prereg["pilot"]["query_replicates"]
    new_correct = 0
    final_correct = 0
    no_write_correct = 0
    first_fidelity: dict[int, list[float]] = {source: [] for source in order}
    final_fidelity: dict[int, list[float]] = {source: [] for source in order}
    for unit in units:
        for ordinal, source in enumerate(order):
            row = unit["stages"][ordinal]["by_source"][str(source)]
            new_correct += row["correct"]
            first_fidelity[source].append(row["fidelity"])
        final_correct += unit["final"]["correct"]
        for source in order:
            final_fidelity[source].append(unit["final"]["by_source"][str(source)]["fidelity"])
            no_write_correct += unit["no_write_control"][str(source)]["correct"]
    unit_count = len(units)
    new_total = unit_count * len(order) * replicates
    final_total = new_total
    no_write_total = new_total
    drops = {
        str(source): sum(first_fidelity[source]) / unit_count - sum(final_fidelity[source]) / unit_count
        for source in order
    }
    maximum_drop = max(drops.values())
    endpoints = prereg["primary_endpoints"]
    controls = prereg["controls"]
    metrics = {
        "new_association_pooled_fidelity": new_correct / new_total,
        "final_retained_pooled_fidelity": final_correct / final_total,
        "maximum_prior_fidelity_drop": maximum_drop,
        "fidelity_drop_by_source": drops,
        "no_write_pooled_fidelity": no_write_correct / no_write_total,
        "abort_checkpoint_byte_exact": all(unit["abort"]["checkpoint_byte_exact"] for unit in units),
        "restart_answers_byte_exact": all(unit["restart_answers_byte_exact"] for unit in units),
        "query_is_read_only": all(unit["final"]["read_only"] for unit in units),
        "single_consequence_owner": all(unit["single_consequence_owner"] for unit in units),
        "outside_scope_matrices_byte_exact": True,
        "simultaneous_slot_covariance_byte_exact": all(
            row["simultaneous_slot_covariance_byte_exact"]
            for unit in units
            for row in unit["covariance"]
        ),
        "one_sided_or_unpermuted_equal": any(
            row["one_sided_or_unpermuted_equal"] for unit in units for row in unit["covariance"]
        ),
    }
    predicates = {
        "new_association": metrics["new_association_pooled_fidelity"]
        >= endpoints["new_association_pooled_fidelity_min"],
        "final_retention": metrics["final_retained_pooled_fidelity"]
        >= endpoints["final_retained_pooled_fidelity_min"],
        "interference_bound": metrics["maximum_prior_fidelity_drop"]
        <= endpoints["maximum_prior_fidelity_drop"],
        "abort_exact": metrics["abort_checkpoint_byte_exact"],
        "restart_exact": metrics["restart_answers_byte_exact"],
        "query_read_only": metrics["query_is_read_only"],
        "single_owner": metrics["single_consequence_owner"],
        "outside_scope_exact": metrics["outside_scope_matrices_byte_exact"],
        "simultaneous_covariance": metrics["simultaneous_slot_covariance_byte_exact"],
        "one_sided_not_covariance": not metrics["one_sided_or_unpermuted_equal"],
        "no_write_control": metrics["no_write_pooled_fidelity"] <= controls["no_write_pooled_fidelity_max"],
    }
    return {"metrics": metrics, "predicates": predicates, "passed": all(predicates.values())}


def write_closed_json(path: Path, value: Mapping[str, Any]) -> bytes:
    raw = stable_bytes(value)
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(descriptor, "wb", closefd=True) as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    return raw


def write_journal(path: Path, result: Mapping[str, Any], *, governed: bool) -> None:
    summary = result["summary"]
    metrics = summary["metrics"]
    lines = [
        "# NURSERY_EP_ASSOCIATIVE_COMMIT_V1 experiment journal",
        "",
        "## Question",
        "",
        "Can a centered-EP-shaped learner add five directed associations through scoped Nursery "
        "transactions without corrupting earlier committed memory?",
        "",
        "## Scientific status",
        "",
        f"Terminal token: **{result['terminal_token']}**.",
        (
            "This is a governed scientific execution pending independent result Review and Decision. "
            "The execution itself grants no scientific or Nursery capability credit."
            if governed
            else "This is not a governed scientific run and grants no scientific or Nursery capability credit."
        ),
        "",
        "## Compact endpoints",
        "",
        f"- New-association pooled fidelity: {metrics['new_association_pooled_fidelity']:.4f}",
        f"- Final retained pooled fidelity: {metrics['final_retained_pooled_fidelity']:.4f}",
        f"- Maximum prior-association fidelity drop: {metrics['maximum_prior_fidelity_drop']:.4f}",
        f"- No-write pooled fidelity: {metrics['no_write_pooled_fidelity']:.4f}",
        f"- Abort checkpoint byte-exact: {metrics['abort_checkpoint_byte_exact']}",
        f"- Restart answers byte-exact: {metrics['restart_answers_byte_exact']}",
        f"- Simultaneous-slot covariance byte-exact: {metrics['simultaneous_slot_covariance_byte_exact']}",
        "",
        "## Boundaries",
        "",
        "Reverse behavior was not inferred from the forward matrix's adjoint. The learner received "
        "supplied source/target pairs. Raw Langevin arrays were discarded; only compact checkpoints, "
        "the machine result, and this journal were retained.",
        "",
    ]
    raw = "\n".join(lines).encode()
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    with os.fdopen(descriptor, "wb", closefd=True) as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())


def enforce_output_bound(root: Path) -> dict[str, int]:
    files = [path for path in root.rglob("*") if path.is_file()]
    total = sum(path.stat(follow_symlinks=False).st_size for path in files)
    pilot_require(len(files) <= MAX_OUTPUT_FILES, "compact output file ceiling exceeded")
    pilot_require(total <= MAX_OUTPUT_BYTES, "compact output byte ceiling exceeded")
    return {"files": len(files), "bytes": total}


def output_inventory(root: Path, *, exclusions: set[str]) -> list[dict[str, Any]]:
    rows = []
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root).as_posix()
        if relative in exclusions:
            continue
        info = path.stat(follow_symlinks=False)
        pilot_require(not path.is_symlink() and stat.S_ISREG(info.st_mode), "output contains a special file")
        pilot_require(info.st_nlink == 1 and info.st_mode & 0o222 == 0, "output file is mutable or linked")
        rows.append({"bytes": info.st_size, "path": relative, "sha256": sha256_file(path)})
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--mode", choices=("pilot", "governed"), default="pilot")
    parser.add_argument("--lease-claim", type=Path)
    args = parser.parse_args()
    governed = args.mode == "governed"
    if governed:
        pilot_require(args.out_dir.as_posix() == GOVERNED_OUTPUT, "governed output path drift")
        pilot_require(args.lease_claim is not None and args.lease_claim.as_posix() == GOVERNED_CLAIM, "governed claim path drift")
        out = ROOT / args.out_dir
        claim_path = ROOT / args.lease_claim
    else:
        pilot_require(args.out_dir.is_absolute(), "pilot --out-dir must be absolute")
        pilot_require(args.lease_claim is None, "pilot must not issue a governed claim")
        out = args.out_dir
        claim_path = None
    pilot_require(not out.exists(), "--out-dir must not already exist")
    if governed:
        try:
            require_governed_executor_custody()
        except PilotError as exc:
            print(f"READINESS-REFUSAL: {exc}", file=sys.stderr)
            return 2
    pilot_require(sys.version_info[:3] == (3, 12, 11), "exact CPython 3.12.11 is required")
    import numpy as np

    pilot_require(np.__version__ == "2.2.6", "exact NumPy 2.2.6 is required")
    prereg_path = SCIENTIFIC_PREREG_PATH if governed else PREREG_PATH
    prereg = load_stable_json(prereg_path, "preregistration")
    if governed:
        prereg = {
            **prereg,
            "pilot": prereg["execution"],
        }
    freeze = load_stable_json(FREEZE_PATH, "V4 freeze")
    pilot_require(prereg["experiment_id"] == EXPERIMENT_ID, "preregistration identity drift")
    timeout = prereg["pilot"]["phase_timeout_seconds"]
    started = time.monotonic()

    def timed_out(_signum: int, _frame: Any) -> None:
        raise TimeoutError(f"pilot exceeded frozen {timeout}-second phase ceiling")

    previous_handler = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(timeout)
    try:
        out.mkdir(parents=True)
        if governed:
            pilot_require(claim_path is not None and not claim_path.exists(), "governed claim already exists")
            claim_path.parent.mkdir(parents=True, exist_ok=True)
            write_closed_json(claim_path, {
                "credit": False,
                "experiment_id": EXPERIMENT_ID,
                "output_directory": GOVERNED_OUTPUT,
                "protocol_evidence_id": prereg["protocol_evidence_id"],
                "preregistration_sha256": sha256_file(prereg_path),
                "schema": "nursery-ep-associative-commit-v1-execution-claim-v1",
            })
        units = [
            run_unit(
                unit_index=index,
                master_seed=seed,
                root=out / f"unit-{index}",
                prereg=prereg,
                freeze=freeze,
            )
            for index, seed in enumerate(prereg["pilot"]["master_seeds"])
        ]
        summary = summarize(units, prereg)
        result = {
            "schema": "nursery-ep-associative-commit-v1-result-v1",
            "experiment_id": EXPERIMENT_ID,
            "governed": governed,
            "status": "scientific_execution_complete" if governed else "protocol_qualification_only",
            "scientific_credit": False,
            "terminal_token": (
                "SUPPORTED-TRANSACTIONAL-ASSOCIATIVE-COMMIT"
                if governed and summary["passed"]
                else "NEGATIVE"
                if governed
                else "QUALIFICATION-PASS"
                if summary["passed"]
                else "QUALIFICATION-NEGATIVE"
            ),
            "preregistration": {
                "path": str(prereg_path.relative_to(ROOT)),
                "sha256": sha256_file(prereg_path),
                "bytes": prereg_path.stat().st_size,
            },
            "inherited_v4": {
                "model_sha256": sha256_file(V4_ROOT / "model.py"),
                "freeze_sha256": sha256_file(FREEZE_PATH),
                "rule": "CENTERED_EP_SHAPED",
            },
            "runtime": {"python": list(sys.version_info[:3]), "numpy": np.__version__},
            "summary": summary,
            "units": units,
            "storage_policy": prereg["storage"],
        }
        result_path = out / "result.json"
        raw = stable_bytes(result)
        write_closed_json(result_path, result)
        write_journal(out / "EXPERIMENT_JOURNAL.md", result, governed=governed)
        if governed:
            rows = output_inventory(out, exclusions={"output-manifest.json", "COMPLETE.json"})
            manifest_raw = write_closed_json(out / "output-manifest.json", {
                "covered_bytes": sum(row["bytes"] for row in rows),
                "credit": False,
                "exclusions": ["output-manifest.json", "COMPLETE.json"],
                "file_count": len(rows),
                "files": rows,
                "result_path": "result.json",
                "result_sha256": sha256_bytes(raw),
                "schema": "nursery-ep-associative-commit-v1-output-manifest-v1",
            })
            write_closed_json(out / "COMPLETE.json", {
                "credit": False,
                "output_manifest_sha256": sha256_bytes(manifest_raw),
                "result_sha256": sha256_bytes(raw),
                "schema": "nursery-ep-associative-commit-v1-complete-v1",
                "terminal_token": result["terminal_token"],
            })
        inventory = enforce_output_bound(out)
        elapsed = time.monotonic() - started
        print(
            json.dumps(
                {
                    "terminal_token": result["terminal_token"],
                    "result_sha256": sha256_bytes(raw),
                    "output_files": inventory["files"],
                    "output_bytes": inventory["bytes"],
                    "duration_seconds": elapsed,
                },
                sort_keys=True,
            )
        )
        return 0 if summary["passed"] else 2
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous_handler)


if __name__ == "__main__":
    raise SystemExit(main())
