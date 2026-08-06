#!/usr/bin/env python3
"""Run the frozen causal-seam cohort exactly once (prereg v2 + v2.1 + A4).

Everything numeric in this file was fixed by a preregistration that strictly
precedes it in Git ancestry:

* `dev/SUBSTRATE_SEAM_PREREG_V2.md`               @ 00ff9fa
* `dev/SUBSTRATE_SEAM_PREREG_V2_1_AMENDMENT.md`   @ 00d2870
* `dev/SUBSTRATE_SEAM_PREREG_V2_2_A4_CLARIFICATION.md` @ 0930d6b

Nothing here may be tuned after those commits.  Seeds 1729 / 20260805 / 104729
are BURNED by the 2026-08-05 correction and appear in this file only as the
transcribed negative fixture -- they are never scored.

Development lane only.  No claim, capability credit, packet promotion, rung
credit, or evidence-ledger entry follows from any output of this script.
"""

from __future__ import annotations

import argparse
import copy
import errno
import hashlib
import json
import os
import secrets
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


LM_CORE = Path(__file__).resolve().parents[1]
if str(LM_CORE) not in sys.path:
    sys.path.insert(0, str(LM_CORE))

from adapters import u1_causal_seam  # noqa: E402
from adapters.u1_causal_replay import two_stage_replay  # noqa: E402
from rig import (  # noqa: E402
    CAUSAL_BACKEND,
    KeyedRNGFactory,
    LivingMindRig,
    REGISTRY_PATH,
    RigConfig,
    RigError,
    SUBSTRATE_BACKEND,
    SUBSTRATE_COUPLING_KEY,
    SUBSTRATE_STEP_KEY,
    canonical_bytes,
    current_implementation_identity,
    current_runtime_identity,
    load_architecture,
    load_json,
    sha256_bytes,
    validate_record,
)

DEV = LM_CORE / "dev"
RAW_DIR = DEV / "substrate_seam_v2_raw"
RESULTS_PATH = DEV / "substrate_seam_v2_results.json"
WALKER_PATH = LM_CORE / "tests" / "causal_trace_walker.py"
PREREG_PATHS = (
    DEV / "SUBSTRATE_SEAM_PREREG_V2.md",
    DEV / "SUBSTRATE_SEAM_PREREG_V2_1_AMENDMENT.md",
    DEV / "SUBSTRATE_SEAM_PREREG_V2_2_A4_CLARIFICATION.md",
)
SOURCE_BINDING_PATHS = (
    LM_CORE / "rig.py",
    LM_CORE / "adapters" / "u1_body.py",
    LM_CORE / "adapters" / "u1_causal_seam.py",
    LM_CORE / "adapters" / "u1_causal_replay.py",
    LM_CORE / "adapters" / "causal_cohort_runner.py",
    WALKER_PATH,
)

# --- frozen constants (prereg v2 section 2, v2.1 A7) -------------------------
NODES = 8
ARM = "substrate_causal_seam_v2"
SCORING_SEEDS = (271828, 3141593, 6180340)
BURNED_SEEDS = (1729, 20260805, 104729)
STEP_SIZE = 0.01
STEP_COUNT = 1200
FINAL_GRADIENT_NORM_MAX = 1e-8
UNSTABLE_STEP_SIZE = 2.5


class OwnershipRefused(RuntimeError):
    """A second process asked for a run another process already owns."""


class OwnershipClaim:
    """A2: an ordinary atomic exclusive claim; the nonce only identifies.

    This is scientific instrumentation, not a security boundary.  It closes the
    two-processes-one-session gap the control plane cannot see, by refusing the
    second claimant of the same run.  No hostile testing is in scope.
    """

    def __init__(self, run_key: str, nonce: str):
        self.path = RAW_DIR / f".ownership-claim-{run_key}.json"
        self.nonce = nonce
        self.acquired = False

    def __enter__(self) -> "OwnershipClaim":
        RAW_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(
            {
                "process_nonce": self.nonce,
                "pid": os.getpid(),
                "claimed_at_unix": time.time(),
            },
            sort_keys=True,
        ).encode("utf-8")
        try:
            handle = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except OSError as error:
            if error.errno == errno.EEXIST:
                raise OwnershipRefused(
                    f"this run is already claimed by another process: {self.path.name}"
                ) from error
            raise
        with os.fdopen(handle, "wb") as stream:
            stream.write(payload)
        self.acquired = True
        return self

    def __exit__(self, *_exc: Any) -> None:
        if self.acquired:
            self.path.unlink(missing_ok=True)
            self.acquired = False


def build_config(
    *,
    root_seed: int,
    step_size: float,
    step_count: int,
    direction: str,
    allow: bool,
    backend: str = CAUSAL_BACKEND,
) -> RigConfig:
    return RigConfig(
        root_seed=root_seed,
        enabled_organs=("BODY",),
        steps=1,
        replicate=0,
        arm=ARM,
        body_backend=backend,
        substrate_nodes=NODES,
        substrate_step_size=step_size,
        substrate_step_count=step_count,
        substrate_direction=direction,
        substrate_allow_unstable_step=allow,
    )


def run_key_of(config: RigConfig) -> str:
    return sha256_bytes(canonical_bytes(config.as_dict()))[:24]


def extract(record: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    coupling: dict[str, Any] | None = None
    steps: list[dict[str, Any]] = []
    for event in record["events"]:
        if event["kind"] != "state_write":
            continue
        if event["state_key"] == SUBSTRATE_COUPLING_KEY:
            coupling = event["payload"]["value"]
        elif event["state_key"] == SUBSTRATE_STEP_KEY:
            steps.append(event["payload"]["value"])
    if coupling is None or not steps:
        raise RigError("the record contains no causal substrate trace")
    return coupling, steps


def energy_deltas(steps: list[dict[str, Any]]) -> dict[str, Any]:
    """T1 is EXACT: one positive float64 delta is a failure, no tolerance."""

    positive: list[dict[str, Any]] = []
    flat = 0
    strictly_down = 0
    worst = 0.0
    for previous, current in zip(steps, steps[1:]):
        delta = current["energy"] - previous["energy"]
        if delta > 0.0:
            positive.append(
                {
                    "step_index": current["step_index"],
                    "energy_before": previous["energy"],
                    "energy_after": current["energy"],
                    "delta": delta,
                }
            )
            worst = max(worst, delta)
        elif delta == 0.0:
            flat += 1
        else:
            strictly_down += 1
    return {
        "transitions": len(steps) - 1,
        "positive_delta_count": len(positive),
        "exactly_flat_count": flat,
        "strictly_decreasing_count": strictly_down,
        "max_positive_delta": worst,
        "first_positive_deltas": positive[:5],
        "non_increasing_every_step": not positive,
    }


def source_bindings() -> list[dict[str, Any]]:
    """A5: the exact source BYTES, not digests alone."""

    bindings = []
    for path in SOURCE_BINDING_PATHS:
        raw = path.read_bytes()
        bindings.append(
            {
                "path": str(path.relative_to(LM_CORE.parents[1])),
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "source": raw.decode("utf-8"),
            }
        )
    return bindings


def prereg_bindings() -> list[dict[str, Any]]:
    return [
        {
            "path": str(path.relative_to(LM_CORE.parents[1])),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
        for path in PREREG_PATHS
    ]


def trajectory_core_of(record: dict[str, Any]) -> dict[str, Any]:
    coupling, steps = extract(record)
    factory = KeyedRNGFactory(record["config"]["root_seed"])
    instance = u1_causal_seam.derive_instance(
        rng_factory=factory,
        organ="BODY",
        arm=record["config"]["arm"],
        episode=0,
        replicate=record["config"]["replicate"],
        component="C0",
        nodes=record["config"]["substrate_nodes"],
    )
    return u1_causal_seam.trajectory_digest_core(
        config=record["config"],
        rng_algorithm_id=KeyedRNGFactory.algorithm_id,
        coupling_descriptor=instance["coupling_descriptor"],
        phase_descriptor=instance["phase_descriptor"],
        coupling_cell=coupling,
        steps=steps,
    )


def trajectory_sha256_of(record: dict[str, Any]) -> str:
    return sha256_bytes(canonical_bytes(trajectory_core_of(record)))


def execute(config: RigConfig) -> dict[str, Any]:
    """One owned causal run.  Never called twice for the same configuration."""

    nonce = secrets.token_hex(32)
    with OwnershipClaim(run_key_of(config), nonce):
        record = LivingMindRig(config, process_nonce=nonce).run()
    return record


def write_json(path: Path, payload: Any) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, allow_nan=False, sort_keys=True, separators=(",", ":")) + "\n"
    path.write_text(text, encoding="utf-8")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# --- forgery construction (T4) ----------------------------------------------


def reseal_full(record: dict[str, Any]) -> dict[str, Any]:
    """Recompute EVERY derived field of a mutated record.

    A forgery that fails because a digest was left stale proves nothing.  This
    rebuilds run identity, event identifiers, the sequence chain, state lineage,
    read-from provenance, the state snapshot and both envelope digests, so each
    mutant is a fully resealed record and only recompute-and-compare replay can
    tell it apart from the genuine one.
    """

    architecture, architecture_identity = load_architecture()
    registry = load_json(REGISTRY_PATH)
    record["architecture"] = {
        **architecture_identity,
        "commit": registry["architecture"]["commit"],
    }
    record["implementation"] = current_implementation_identity()
    record["run_id"] = sha256_bytes(
        canonical_bytes(
            {
                "architecture": record["architecture"],
                "config": record["config"],
                "implementation": record["implementation"],
            }
        )
    )
    remap: dict[str, str] = {}
    cells: dict[tuple[str, str], dict[str, Any]] = {}
    previous_id: str | None = None
    for index, event in enumerate(record["events"]):
        old_id = event["event_id"]
        event["run_id"] = record["run_id"]
        event["index"] = index
        event["sequence_parent"] = previous_id
        if event["kind"] == "state_write":
            key = (event["organ"], event["state_key"])
            value = event["payload"]["value"]
            event["payload"]["value_sha256"] = sha256_bytes(canonical_bytes(value))
            prior = cells.get(key)
            event["payload"]["version"] = 1 if prior is None else prior["version"] + 1
            event["state_parent"] = None if prior is None else prior["write_event_id"]
            event["data_parents"] = [
                {"role": parent["role"], "read_event_id": remap[parent["read_event_id"]]}
                for parent in sorted(event["data_parents"], key=lambda item: item["role"])
            ]
        else:
            key = (event["payload"]["owner"], event["payload"]["key"])
            cell = cells[key]
            event["state_parent"] = None
            event["payload"]["value"] = copy.deepcopy(cell["value"])
            event["payload"]["value_sha256"] = cell["value_sha256"]
            event["payload"]["version"] = cell["version"]
            event["payload"]["source_write_event_id"] = cell["write_event_id"]
            event["data_parents"] = [
                {"role": "source", "write_event_id": cell["write_event_id"]}
            ]
        core = {name: value for name, value in event.items() if name != "event_id"}
        new_id = sha256_bytes(canonical_bytes(core))
        event["event_id"] = new_id
        remap[old_id] = new_id
        if event["kind"] == "state_write":
            cells[key] = {
                "write_event_id": new_id,
                "previous_write_event_id": None
                if key not in cells
                else cells[key]["write_event_id"],
                "version": event["payload"]["version"],
                "value": copy.deepcopy(event["payload"]["value"]),
                "value_sha256": event["payload"]["value_sha256"],
            }
        previous_id = new_id
    state: dict[str, dict[str, Any]] = {organ: {} for organ in record["state"]}
    for (organ, key), cell in cells.items():
        state[organ][key] = {
            "value": copy.deepcopy(cell["value"]),
            "value_sha256": cell["value_sha256"],
            "version": cell["version"],
            "write_event_id": cell["write_event_id"],
            "previous_write_event_id": cell["previous_write_event_id"],
        }
    record["state"] = {
        organ: dict(sorted(values.items())) for organ, values in sorted(state.items())
    }
    trace_core = {
        "run_id": record["run_id"],
        "architecture": record["architecture"],
        "config": record["config"],
        "implementation": record["implementation"],
        "state": record["state"],
        "read_grants": record["read_grants"],
        "events": record["events"],
    }
    record["trace_sha256"] = sha256_bytes(canonical_bytes(trace_core))
    envelope = {name: value for name, value in record.items() if name != "record_sha256"}
    record["record_sha256"] = sha256_bytes(canonical_bytes(envelope))
    return record


def _step_write_indices(record: dict[str, Any]) -> list[int]:
    return [
        index
        for index, event in enumerate(record["events"])
        if event["kind"] == "state_write" and event["state_key"] == SUBSTRATE_STEP_KEY
    ]


def forge_altered_energy(record: dict[str, Any], target_step: int = 600) -> dict[str, Any]:
    mutant = copy.deepcopy(record)
    target = _step_write_indices(mutant)[target_step]
    mutant["events"][target]["payload"]["value"]["energy"] -= 1e-6
    return reseal_full(mutant)


def forge_deleted_step(record: dict[str, Any], victim_step: int = 600) -> dict[str, Any]:
    """Stronger than the frozen text: the declared step count is fixed up too."""

    mutant = copy.deepcopy(record)
    writes = _step_write_indices(mutant)
    victim = writes[victim_step]
    # the two reads that feed this write immediately precede it
    del mutant["events"][victim - 2 : victim + 1]
    shifted = 0
    for event in mutant["events"]:
        if event["kind"] == "state_write" and event["state_key"] == SUBSTRATE_STEP_KEY:
            if event["payload"]["value"]["step_index"] >= victim_step:
                event["payload"]["value"]["step_index"] -= 1
                shifted += 1
    mutant["config"]["substrate_step_count"] -= 1
    for event in mutant["events"]:
        if event["kind"] == "state_write" and event["state_key"] == SUBSTRATE_COUPLING_KEY:
            event["payload"]["value"]["step_count"] -= 1
    assert shifted > 0
    return reseal_full(mutant)


def forge_swapped_seed(record: dict[str, Any], seed: int = BURNED_SEEDS[0]) -> dict[str, Any]:
    mutant = copy.deepcopy(record)
    if mutant["config"]["root_seed"] == seed:
        raise ValueError("a seed swap to the record's own seed forges nothing")
    mutant["config"]["root_seed"] = seed
    return reseal_full(mutant)


def forge_swapped_coupling(record: dict[str, Any], other: list[list[float]]) -> dict[str, Any]:
    mutant = copy.deepcopy(record)
    for event in mutant["events"]:
        if event["kind"] == "state_write" and event["state_key"] == SUBSTRATE_COUPLING_KEY:
            value = event["payload"]["value"]
            value["runtime_coupling"] = copy.deepcopy(other)
            value["runtime_coupling_sha256"] = u1_causal_seam.float_matrix_sha256(other)
            bound = u1_causal_seam.gradient_lipschitz_bound(other, len(other))
            value["gradient_lipschitz_bound"] = bound
            value["max_stable_step"] = u1_causal_seam.max_stable_step(bound)
    return reseal_full(mutant)


def forge_non_euler(record: dict[str, Any]) -> dict[str, Any]:
    """A6: internally consistent, monotone, correctly shaped -- but not Euler.

    Heun's method on the same drift field.  Every energy and gradient norm is
    the true energy and gradient norm OF THE FABRICATED STATE, so the record is
    self-consistent; only recomputing the transition rule exposes it.
    """

    import numpy as np

    mutant = copy.deepcopy(record)
    coupling, _ = extract(mutant)
    matrix = np.asarray(coupling["runtime_coupling"], dtype=np.float64)
    nodes = coupling["node_count"]
    step = coupling["step_size"]
    sign = u1_causal_seam.direction_sign(coupling["direction"])
    energy_coupling = u1_causal_seam.runtime_to_energy_coupling(matrix, nodes)
    phase = np.asarray(coupling["initial_phase"], dtype=np.float64)
    fabricated: list[dict[str, Any]] = []
    energy, norm = u1_causal_seam.observe(phase, energy_coupling)
    fabricated.append(
        {"energy": energy, "gradient_norm": norm, "phase": [float(x) for x in phase.tolist()]}
    )
    for _ in range(coupling["step_count"]):
        first = u1_causal_seam.runtime_drift(phase, matrix)
        predictor = phase + (sign * step) * first
        second = u1_causal_seam.runtime_drift(predictor, matrix)
        phase = phase + (sign * step * 0.5) * (first + second)
        energy, norm = u1_causal_seam.observe(phase, energy_coupling)
        fabricated.append(
            {
                "energy": energy,
                "gradient_norm": norm,
                "phase": [float(x) for x in phase.tolist()],
            }
        )
    cursor = 0
    for event in mutant["events"]:
        if event["kind"] == "state_write" and event["state_key"] == SUBSTRATE_STEP_KEY:
            event["payload"]["value"].update(fabricated[cursor])
            cursor += 1
    assert cursor == len(fabricated)
    return reseal_full(mutant)


def forge_rewired_parents(record: dict[str, Any], target_step: int = 700) -> dict[str, Any]:
    """Step 700's write claims step 698 as its predecessor: only the link lies.

    Every number in the record stays true; the only falsehood is the causal
    claim.  Recompute-and-compare on values alone cannot see this, which is why
    stage 2 also follows the receipts.
    """

    mutant = copy.deepcopy(record)
    writes = _step_write_indices(mutant)
    target = writes[target_step]
    earlier_read = mutant["events"][writes[target_step - 1] - 2]
    assert earlier_read["kind"] == "state_read"
    assert earlier_read["state_key"].endswith(SUBSTRATE_STEP_KEY)
    for parent in mutant["events"][target]["data_parents"]:
        if parent["role"] == "previous_state":
            parent["read_event_id"] = earlier_read["event_id"]
    return reseal_full(mutant)


def judge_forgery(name: str, description: str, mutant: dict[str, Any]) -> dict[str, Any]:
    try:
        validate_record(mutant)
        structurally_valid = True
        structural_reason = ""
    except RigError as error:
        structurally_valid = False
        structural_reason = str(error)
    verdict = two_stage_replay(mutant)
    return {
        "id": name,
        "description": description,
        "record_sha256": mutant["record_sha256"],
        "passes_rig_structural_validation": structurally_valid,
        "rig_structural_reason": structural_reason,
        "replay_accepted": verdict["accepted"],
        "replay_rejected_at_stage": verdict["rejected_at_stage"],
        "replay_reason": verdict["reason"],
        "replay_detail": verdict["detail"],
        "rejected": not verdict["accepted"],
    }


# --- walker (T5) -------------------------------------------------------------


def run_walker(paths: list[Path]) -> dict[str, Any]:
    result = subprocess.run(
        [sys.executable, str(WALKER_PATH), *[str(path) for path in paths]],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return {
        "exit_code": result.returncode,
        "verdicts": json.loads(result.stdout),
        "stderr": result.stderr.decode("utf-8", errors="replace"),
    }


# --- fresh-process determinism (T3) -----------------------------------------


def fresh_process_trajectory(seed: int) -> dict[str, Any]:
    result = subprocess.run(
        [
            sys.executable,
            str(Path(__file__).resolve()),
            "--emit-trajectory",
            "--seed",
            str(seed),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return json.loads(result.stdout)


def emit_trajectory(seed: int) -> int:
    config = build_config(
        root_seed=seed, step_size=STEP_SIZE, step_count=STEP_COUNT, direction="descend", allow=False
    )
    record = execute(config)
    print(
        json.dumps(
            {
                "root_seed": seed,
                "trajectory_sha256": trajectory_sha256_of(record),
                "record_sha256": record["record_sha256"],
                "process_nonce": record["process_nonce"],
                "pid": os.getpid(),
            },
            sort_keys=True,
        )
    )
    return 0


# --- the cohort --------------------------------------------------------------


def raw_record(kind: str, record: dict[str, Any], *, full_events: bool) -> dict[str, Any]:
    coupling, steps = extract(record)
    core = trajectory_core_of(record)
    payload: dict[str, Any] = {
        "schema_version": 1,
        "kind": kind,
        "authority": "development_only_no_claim_or_rung_credit",
        "prereg": prereg_bindings(),
        "run_id": record["run_id"],
        "process_nonce": record["process_nonce"],
        "config": record["config"],
        "implementation": record["implementation"],
        "runtime": record["runtime"],
        "seam": u1_causal_seam.seam_identity(),
        "coupling_cell": coupling,
        "trajectory_core": core,
        "trajectory_sha256": sha256_bytes(canonical_bytes(core)),
        "record_sha256": record["record_sha256"],
        "trace_sha256": record["trace_sha256"],
        "steps": steps,
        "energy_deltas": energy_deltas(steps),
        "source_bindings": source_bindings(),
        "events_included": full_events,
    }
    if full_events:
        payload["rig_record"] = record
    return payload


def scoring_run(seed: int) -> dict[str, Any]:
    config = build_config(
        root_seed=seed, step_size=STEP_SIZE, step_count=STEP_COUNT, direction="descend", allow=False
    )
    record = execute(config)
    validate_record(record)
    coupling, steps = extract(record)
    assert coupling["step_size"] < coupling["max_stable_step"], "prereg section 2 requires h < h_max"
    raw = raw_record("lm_core_causal_seam_raw_record", record, full_events=True)
    path = RAW_DIR / f"scoring_seed_{seed}.json"
    file_digest = write_json(path, raw)
    replay = two_stage_replay(record)
    fresh = fresh_process_trajectory(seed)
    deltas = energy_deltas(steps)
    return {
        "id": f"S-{seed}",
        "root_seed": seed,
        "config": record["config"],
        "run_id": record["run_id"],
        "process_nonce": record["process_nonce"],
        "raw_record_path": str(path.relative_to(LM_CORE.parents[1])),
        "raw_record_sha256": file_digest,
        "record_sha256": record["record_sha256"],
        "trace_sha256": record["trace_sha256"],
        "trajectory_sha256": raw["trajectory_sha256"],
        "event_count": len(record["events"]),
        "expected_event_count": 2 + 3 * STEP_COUNT,
        "gradient_lipschitz_bound": coupling["gradient_lipschitz_bound"],
        "max_stable_step": coupling["max_stable_step"],
        "step_size_over_max_stable_step": coupling["step_size"] / coupling["max_stable_step"],
        "initial_energy": steps[0]["energy"],
        "final_energy": steps[-1]["energy"],
        "initial_gradient_norm": steps[0]["gradient_norm"],
        "final_gradient_norm": steps[-1]["gradient_norm"],
        "energy_deltas": deltas,
        "T1_pass": deltas["non_increasing_every_step"],
        "T2_pass": steps[-1]["gradient_norm"] <= FINAL_GRADIENT_NORM_MAX,
        "T3_fresh_process": fresh,
        "T3_pass": fresh["trajectory_sha256"] == raw["trajectory_sha256"],
        "T3_record_digest_differs_as_A1_predicts": (
            fresh["record_sha256"] != record["record_sha256"]
        ),
        "replay_accepted": replay["accepted"],
        "replay_trajectory_sha256": replay.get("trajectory_sha256"),
        "replay_reason": replay["reason"],
    }


def negative_control(seed: int, kind: str) -> dict[str, Any]:
    if kind == "ascend":
        config = build_config(
            root_seed=seed,
            step_size=STEP_SIZE,
            step_count=STEP_COUNT,
            direction="ascend",
            allow=False,
        )
        bound_assertion = None
    elif kind == "unstable":
        instance = u1_causal_seam.derive_instance(
            rng_factory=KeyedRNGFactory(seed),
            organ="BODY",
            arm=ARM,
            episode=0,
            replicate=0,
            component="C0",
            nodes=NODES,
        )
        bound = u1_causal_seam.gradient_lipschitz_bound(instance["runtime_coupling"], NODES)
        h_max = u1_causal_seam.max_stable_step(bound)
        # A7: per-instance fact, asserted before the control runs.
        assert UNSTABLE_STEP_SIZE > h_max, (UNSTABLE_STEP_SIZE, h_max)
        bound_assertion = {
            "gradient_lipschitz_bound": bound,
            "max_stable_step": h_max,
            "step_size": UNSTABLE_STEP_SIZE,
            "step_size_over_max_stable_step": UNSTABLE_STEP_SIZE / h_max,
            "asserted_step_exceeds_bound": True,
        }
        config = build_config(
            root_seed=seed,
            step_size=UNSTABLE_STEP_SIZE,
            step_count=STEP_COUNT,
            direction="descend",
            allow=True,
        )
    else:
        raise ValueError(kind)
    record = execute(config)
    validate_record(record)
    coupling, steps = extract(record)
    raw = raw_record("lm_core_causal_seam_raw_control_record", record, full_events=False)
    path = RAW_DIR / f"control_{kind}_seed_{seed}.json"
    file_digest = write_json(path, raw)
    deltas = energy_deltas(steps)
    return {
        "id": f"NC-{'A' if kind == 'ascend' else 'B'}-{seed}",
        "kind": kind,
        "root_seed": seed,
        "config": record["config"],
        "raw_record_path": str(path.relative_to(LM_CORE.parents[1])),
        "raw_record_sha256": file_digest,
        "record_sha256": record["record_sha256"],
        "trajectory_sha256": raw["trajectory_sha256"],
        "a7_bound_assertion": bound_assertion,
        "gradient_lipschitz_bound": coupling["gradient_lipschitz_bound"],
        "max_stable_step": coupling["max_stable_step"],
        "final_gradient_norm": steps[-1]["gradient_norm"],
        "energy_deltas": deltas,
        "violates_T1_as_required": not deltas["non_increasing_every_step"],
    }


def transcribed_negative_fixture() -> dict[str, Any]:
    """T5's teeth: the retracted transcribed seam must FAIL the walker.

    The fixture is given a valid process nonce deliberately, so that the walker
    cannot dismiss it on a custody technicality: it has to fail on the GRAMMAR,
    which is the property under test.
    """

    config = build_config(
        root_seed=BURNED_SEEDS[0],
        step_size=STEP_SIZE,
        step_count=STEP_COUNT,
        direction="descend",
        allow=False,
        backend=SUBSTRATE_BACKEND,
    )
    record = LivingMindRig(config, process_nonce=secrets.token_hex(32)).run()
    validate_record(record)
    path = RAW_DIR / "negative_fixture_transcribed_seed_1729.json"
    digest = write_json(
        path,
        {
            "schema_version": 1,
            "kind": "lm_core_transcribed_seam_negative_fixture",
            "authority": "development_only_no_claim_or_rung_credit",
            "purpose": (
                "T5 negative fixture: a run of the RETRACTED transcribed seam "
                "(burned seed 1729, never scored). The independent walker must FAIL "
                "on it; a walker that passes it has no teeth."
            ),
            "config": record["config"],
            "record_sha256": record["record_sha256"],
            "rig_record": record,
        },
    )
    return {
        "path": path,
        "relative_path": str(path.relative_to(LM_CORE.parents[1])),
        "raw_record_sha256": digest,
        "record_sha256": record["record_sha256"],
        "event_count": len(record["events"]),
        "state_read_events": sum(1 for e in record["events"] if e["kind"] == "state_read"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit-trajectory", action="store_true")
    parser.add_argument("--seed", type=int, default=None)
    arguments = parser.parse_args()
    if arguments.emit_trajectory:
        if arguments.seed is None:
            raise SystemExit("--emit-trajectory requires --seed")
        return emit_trajectory(arguments.seed)

    started = time.time()
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    scoring = [scoring_run(seed) for seed in SCORING_SEEDS]
    controls = [
        negative_control(seed, kind)
        for seed in SCORING_SEEDS
        for kind in ("ascend", "unstable")
    ]

    # T4 -- six fully resealed forgeries built from the first scoring record.
    base_path = RAW_DIR / f"scoring_seed_{SCORING_SEEDS[0]}.json"
    base_record = json.loads(base_path.read_text(encoding="utf-8"))["rig_record"]
    other_instance = u1_causal_seam.derive_instance(
        rng_factory=KeyedRNGFactory(SCORING_SEEDS[1]),
        organ="BODY",
        arm=ARM,
        episode=0,
        replicate=0,
        component="C0",
        nodes=NODES,
    )
    other_coupling = [
        [float(x) for x in row] for row in other_instance["runtime_coupling"].tolist()
    ]
    forgeries = [
        judge_forgery(
            "F-a",
            "one interior energy value altered (step 600), record fully resealed",
            forge_altered_energy(base_record),
        ),
        judge_forgery(
            "F-b",
            "step 600 deleted, indices re-consecutived AND the declared step count "
            "reduced to match, record fully resealed",
            forge_deleted_step(base_record),
        ),
        judge_forgery(
            "F-c",
            "seed field replaced with a burned seed, trajectory kept, record fully resealed",
            forge_swapped_seed(base_record),
        ),
        judge_forgery(
            "F-d",
            "coupling matrix replaced with another seed's coupling, digest and "
            "Lipschitz bound recomputed, record fully resealed",
            forge_swapped_coupling(base_record, other_coupling),
        ),
        judge_forgery(
            "F-e",
            "internally consistent NON-EULER trajectory (Heun) on the true instance, "
            "true energies and gradients of the fabricated states, record fully resealed",
            forge_non_euler(base_record),
        ),
        judge_forgery(
            "F-f",
            "data_parents rewired so step 700's write claims step 698 as its "
            "predecessor (one step skipped), record fully resealed",
            forge_rewired_parents(base_record),
        ),
    ]

    # T5 -- independent walker on every scoring record plus the negative fixture.
    fixture = transcribed_negative_fixture()
    scoring_paths = [RAW_DIR / f"scoring_seed_{seed}.json" for seed in SCORING_SEEDS]
    walker_positive = run_walker(scoring_paths)
    walker_negative = run_walker([fixture["path"]])

    t1 = all(case["T1_pass"] for case in scoring)
    t2 = all(case["T2_pass"] for case in scoring)
    t3 = all(case["T3_pass"] for case in scoring)
    t4 = all(case["rejected"] for case in forgeries) and all(
        case["replay_rejected_at_stage"] == 1 for case in forgeries if case["id"] == "F-c"
    ) and all(
        case["replay_detail"].get("step_index") == 1
        for case in forgeries
        if case["id"] == "F-e"
    )
    t5 = (
        walker_positive["exit_code"] == 0
        and all(item["passed"] for item in walker_positive["verdicts"].values())
        and walker_negative["exit_code"] != 0
        and not any(item["passed"] for item in walker_negative["verdicts"].values())
    )
    nc = all(case["violates_T1_as_required"] for case in controls)
    replay_positive = all(case["replay_accepted"] for case in scoring)

    verdicts = {
        "T1_energy_non_increasing_exact_float64": t1,
        "T2_final_gradient_norm_at_or_below_1e-8": t2,
        "T3_trajectory_sha256_reproduced_by_fresh_process": t3,
        "T4_every_resealed_forgery_rejected": t4,
        "T5_independent_walker_passes_scoring_and_fails_transcribed": t5,
        "NC_dynamics_negative_controls_violate_T1": nc,
        "replay_accepts_the_genuine_runs": replay_positive,
    }
    full_pass = all(verdicts.values())
    results = {
        "schema_version": 1,
        "kind": "lm_core_causal_substrate_seam_results_v2",
        "authority": "development_only_no_claim_or_rung_credit",
        "prereg": prereg_bindings(),
        "runner": {
            "path": str(Path(__file__).resolve().relative_to(LM_CORE.parents[1])),
            "sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
        "implementation": current_implementation_identity(),
        "runtime": current_runtime_identity(KeyedRNGFactory.algorithm_id),
        "seam": u1_causal_seam.seam_identity(),
        "frozen_parameters": {
            "nodes": NODES,
            "arm": ARM,
            "scoring_seeds": list(SCORING_SEEDS),
            "burned_seeds_never_scored": list(BURNED_SEEDS),
            "step_size": STEP_SIZE,
            "step_count": STEP_COUNT,
            "final_gradient_norm_max": FINAL_GRADIENT_NORM_MAX,
            "unstable_control_step_size": UNSTABLE_STEP_SIZE,
            "expected_events_per_run": 2 + 3 * STEP_COUNT,
        },
        "scoring_runs": scoring,
        "negative_controls": controls,
        "forgeries": forgeries,
        "walker": {
            "path": str(WALKER_PATH.relative_to(LM_CORE.parents[1])),
            "sha256": hashlib.sha256(WALKER_PATH.read_bytes()).hexdigest(),
            "scoring": walker_positive,
            "transcribed_negative_fixture": {
                **{k: v for k, v in fixture.items() if k != "path"},
                "walker": walker_negative,
            },
        },
        "verdicts": verdicts,
        "outcome": "development_demonstration" if full_pass else "not_demonstrated",
        "outcome_ceiling": (
            "Even on a full pass this is a preregistered, causally traced DEVELOPMENT "
            "DEMONSTRATION only: independent_validation stays not_reviewed, "
            "integration_status stays not_integrated, counts_toward_gate stays false."
        ),
        "elapsed_seconds": round(time.time() - started, 3),
    }
    digest = write_json(RESULTS_PATH, results)
    print(json.dumps(verdicts, indent=2, sort_keys=True))
    print(json.dumps({"outcome": results["outcome"], "results_sha256": digest}, indent=2))
    for case in scoring:
        print(
            f"{case['id']:>12}  events={case['event_count']}"
            f"  h/h_max={case['step_size_over_max_stable_step']:.6f}"
            f"  E0={case['initial_energy']:.12f}  Ef={case['final_energy']:.12f}"
            f"  |grad|f={case['final_gradient_norm']:.6e}"
            f"  positive={case['energy_deltas']['positive_delta_count']}"
            f"  flat={case['energy_deltas']['exactly_flat_count']}"
            f"  traj={case['trajectory_sha256'][:16]}"
        )
    for case in controls:
        print(
            f"{case['id']:>16}  positive={case['energy_deltas']['positive_delta_count']}"
            f"  violates_T1={case['violates_T1_as_required']}"
        )
    for case in forgeries:
        print(
            f"{case['id']:>12}  rejected={case['rejected']}"
            f"  stage={case['replay_rejected_at_stage']}"
            f"  rig_structural_pass={case['passes_rig_structural_validation']}"
            f"  reason={case['replay_reason']}"
        )
    return 0 if full_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
