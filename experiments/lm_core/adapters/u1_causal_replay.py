"""Two-stage replay for the causal substrate seam (prereg v2.1 A3).

Replay trusts nothing embedded.

* **Stage 1** regenerates the coupling matrix, the initial phase vector and the
  keyed stream identifiers FROM THE RECORDED SEED through the frozen derivation
  (`u1_causal_seam.derive_instance`) and fails on any mismatch with the copies
  embedded in the record.  This is what kills a swapped seed (F-c) and a swapped
  coupling (F-d): the regenerated instance cannot match.
* **Stage 2** recomputes every float64 transition, energy and gradient norm from
  the REGENERATED inputs and compares value-by-value, and verifies that each
  successor write is causally parented on a read of its immediate predecessor
  and on a read of the immutable coupling-initialization write.  This is what
  kills an altered energy (F-a), a deleted step (F-b), a plausible but non-Euler
  trajectory (F-e) and rewired data parents (F-f).

A6, stated plainly and not worked around: this proves transition consistency and
recorded causation.  It cannot distinguish a genuine online run from an exact
offline reenactment of the same map.  That residual is carried by the custody
layer, not by this file.

Replay deliberately re-derives everything from `record["events"]`.  Summary
fields, `state`, and the record's own digests are not inputs to the verdict.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np


LM_CORE = Path(__file__).resolve().parents[1]
if str(LM_CORE) not in sys.path:
    sys.path.insert(0, str(LM_CORE))

from adapters import u1_causal_seam  # noqa: E402
from rig import (  # noqa: E402
    CAUSAL_BACKEND,
    KeyedRNGFactory,
    SUBSTRATE_CLOCK,
    SUBSTRATE_COUPLING_KEY,
    SUBSTRATE_ORGAN,
    SUBSTRATE_STEP_KEY,
)


REPLAY_ID = "lm-core-u1-causal-replay-v2"


class CausalReplayRejection(Exception):
    """A record failed two-stage replay."""

    def __init__(self, stage: int, reason: str, *, detail: dict[str, Any] | None = None):
        super().__init__(f"stage {stage}: {reason}")
        self.stage = stage
        self.reason = reason
        self.detail = detail or {}


def _reject(stage: int, reason: str, **detail: Any) -> None:
    raise CausalReplayRejection(stage, reason, detail=detail)


def _as_float_list(value: Any, stage: int, label: str) -> list[float]:
    if not isinstance(value, list) or not value:
        _reject(stage, f"{label} is not a non-empty list")
    for item in value:
        if isinstance(item, bool) or not isinstance(item, float):
            _reject(stage, f"{label} contains a non-float entry")
    return list(value)


def _first_difference(
    recomputed: np.ndarray, recorded: list[float]
) -> tuple[int, float, float] | None:
    if recomputed.size != len(recorded):
        return (-1, float(recomputed.size), float(len(recorded)))
    for index in range(recomputed.size):
        left = float(recomputed[index])
        right = recorded[index]
        if left != right:
            return (index, left, right)
    return None


def extract_trace(record: dict[str, Any]) -> dict[str, Any]:
    """Pull the causal trace out of the raw event log, trusting no summary."""

    events = record.get("events")
    if not isinstance(events, list) or not events:
        _reject(1, "record contains no events")
    by_id: dict[str, dict[str, Any]] = {}
    coupling_write: dict[str, Any] | None = None
    step_writes: list[dict[str, Any]] = []
    for event in events:
        if not isinstance(event, dict):
            _reject(1, "event is not an object")
        event_id = event.get("event_id")
        if not isinstance(event_id, str) or event_id in by_id:
            _reject(1, "event identifiers are missing or not unique")
        by_id[event_id] = event
        if event.get("kind") != "state_write":
            continue
        if event.get("state_key") == SUBSTRATE_COUPLING_KEY:
            if coupling_write is not None:
                _reject(1, "more than one coupling-initialization write")
            coupling_write = event
        elif event.get("state_key") == SUBSTRATE_STEP_KEY:
            step_writes.append(event)
    if coupling_write is None:
        _reject(1, "record contains no coupling-initialization write")
    if not step_writes:
        _reject(1, "record contains no substrate step writes")
    return {"by_id": by_id, "coupling_write": coupling_write, "step_writes": step_writes}


def stage_one(record: dict[str, Any], trace: dict[str, Any]) -> dict[str, Any]:
    """Regenerate the instance from the seed; refuse to trust the record."""

    config = record.get("config")
    if not isinstance(config, dict):
        _reject(1, "record has no config")
    if config.get("body_backend") != CAUSAL_BACKEND:
        _reject(1, "record was not produced by the causal seam", backend=config.get("body_backend"))
    for name in ("root_seed", "replicate", "steps", "substrate_nodes", "substrate_step_count"):
        value = config.get(name)
        if isinstance(value, bool) or not isinstance(value, int):
            _reject(1, f"config {name} is not an integer")
    if config.get("steps") != 1:
        _reject(1, "the causal grammar is defined for exactly one episode")
    arm = config.get("arm")
    if not isinstance(arm, str) or not arm:
        _reject(1, "config arm is not a non-empty string")

    factory = KeyedRNGFactory(config["root_seed"])
    instance = u1_causal_seam.derive_instance(
        rng_factory=factory,
        organ=SUBSTRATE_ORGAN,
        arm=arm,
        episode=0,
        replicate=config["replicate"],
        component=SUBSTRATE_CLOCK,
        nodes=config["substrate_nodes"],
    )
    regenerated_coupling = instance["runtime_coupling"]
    regenerated_phase = instance["initial_phase"]

    cell = trace["coupling_write"].get("payload", {}).get("value")
    if not isinstance(cell, dict):
        _reject(1, "coupling-initialization write has no value")
    nodes = cell.get("node_count")
    if nodes != config["substrate_nodes"]:
        _reject(1, "recorded node count disagrees with the config", recorded=nodes)
    if cell.get("step_count") != config["substrate_step_count"]:
        _reject(1, "recorded step count disagrees with the config")
    if cell.get("step_size") != config["substrate_step_size"]:
        _reject(1, "recorded step size disagrees with the config")
    if cell.get("direction") != config["substrate_direction"]:
        _reject(1, "recorded direction disagrees with the config")
    if cell.get("allow_unstable_step") != config["substrate_allow_unstable_step"]:
        _reject(1, "recorded unstable-step flag disagrees with the config")

    recorded_matrix = cell.get("runtime_coupling")
    if not isinstance(recorded_matrix, list) or len(recorded_matrix) != nodes:
        _reject(1, "recorded coupling matrix has the wrong shape")
    for row_index, row in enumerate(recorded_matrix):
        recorded_row = _as_float_list(row, 1, f"coupling row {row_index}")
        difference = _first_difference(regenerated_coupling[row_index], recorded_row)
        if difference is not None:
            _reject(
                1,
                "regenerated coupling does not match the embedded coupling",
                row=row_index,
                column=difference[0],
                regenerated=difference[1],
                recorded=difference[2],
            )
    recorded_phase = _as_float_list(cell.get("initial_phase"), 1, "initial phase")
    difference = _first_difference(regenerated_phase, recorded_phase)
    if difference is not None:
        _reject(
            1,
            "regenerated initial phase does not match the embedded initial phase",
            site=difference[0],
            regenerated=difference[1],
            recorded=difference[2],
        )
    if cell.get("runtime_coupling_sha256") != u1_causal_seam.float_matrix_sha256(recorded_matrix):
        _reject(1, "embedded coupling digest does not match the embedded coupling")
    if cell.get("initial_phase_sha256") != u1_causal_seam.float_vector_sha256(recorded_phase):
        _reject(1, "embedded initial-phase digest does not match the embedded phase")

    coupling_stream_id = instance["coupling_descriptor"]["stream_id"]
    phase_stream_id = instance["phase_descriptor"]["stream_id"]
    if trace["coupling_write"]["payload"].get("stream_id") != coupling_stream_id:
        _reject(1, "coupling write carries a stream id the seed does not derive")
    for write in trace["step_writes"]:
        if write["payload"].get("stream_id") != phase_stream_id:
            _reject(1, "a step write carries a stream id the seed does not derive")

    bound = u1_causal_seam.gradient_lipschitz_bound(regenerated_coupling, nodes)
    stable = u1_causal_seam.max_stable_step(bound)
    if cell.get("gradient_lipschitz_bound") != bound:
        _reject(1, "recorded Lipschitz bound is not the bound of the regenerated coupling")
    if cell.get("max_stable_step") != stable:
        _reject(1, "recorded stability bound is not the bound of the regenerated coupling")

    return {
        "config": config,
        "coupling": regenerated_coupling,
        "initial_phase": regenerated_phase,
        "coupling_descriptor": instance["coupling_descriptor"],
        "phase_descriptor": instance["phase_descriptor"],
        "coupling_cell": cell,
        "gradient_lipschitz_bound": bound,
        "max_stable_step": stable,
    }


def stage_two(trace: dict[str, Any], regenerated: dict[str, Any]) -> dict[str, Any]:
    """Recompute the trajectory and verify the recorded causal links."""

    config = regenerated["config"]
    coupling = regenerated["coupling"]
    nodes = config["substrate_nodes"]
    step_count = config["substrate_step_count"]
    step_size = config["substrate_step_size"]
    sign = u1_causal_seam.direction_sign(config["substrate_direction"])
    energy_coupling = u1_causal_seam.runtime_to_energy_coupling(coupling, nodes)

    writes = trace["step_writes"]
    if len(writes) != step_count + 1:
        _reject(
            2,
            "recorded step count does not match the declared step count",
            recorded=len(writes),
            expected=step_count + 1,
        )
    values = [write["payload"]["value"] for write in writes]
    for index, value in enumerate(values):
        if value.get("step_index") != index:
            _reject(2, "step indices are not a contiguous run from zero", at=index)

    phase = np.array(regenerated["initial_phase"], dtype=np.float64, copy=True)
    energy, gradient_norm = u1_causal_seam.observe(phase, energy_coupling)
    _compare_state(0, phase, energy, gradient_norm, values[0])

    coupling_write_id = trace["coupling_write"]["event_id"]
    by_id = trace["by_id"]
    for index in range(1, step_count + 1):
        phase = u1_causal_seam.euler_step(phase, coupling, step_size, sign)
        energy, gradient_norm = u1_causal_seam.observe(phase, energy_coupling)
        _compare_state(index, phase, energy, gradient_norm, values[index])
        _verify_parents(
            index=index,
            write=writes[index],
            predecessor_write_id=writes[index - 1]["event_id"],
            coupling_write_id=coupling_write_id,
            by_id=by_id,
        )

    return {
        "steps_recomputed": step_count + 1,
        "final_energy": values[-1]["energy"],
        "final_gradient_norm": values[-1]["gradient_norm"],
    }


def _compare_state(
    index: int,
    phase: np.ndarray,
    energy: float,
    gradient_norm: float,
    recorded: dict[str, Any],
) -> None:
    recorded_phase = _as_float_list(recorded.get("phase"), 2, f"step {index} phase")
    difference = _first_difference(phase, recorded_phase)
    if difference is not None:
        _reject(
            2,
            "recomputed transition does not match the recorded phase",
            step_index=index,
            site=difference[0],
            recomputed=difference[1],
            recorded=difference[2],
        )
    if recorded.get("energy") != energy:
        _reject(
            2,
            "recomputed energy does not match the recorded energy",
            step_index=index,
            recomputed=energy,
            recorded=recorded.get("energy"),
        )
    if recorded.get("gradient_norm") != gradient_norm:
        _reject(
            2,
            "recomputed gradient norm does not match the recorded gradient norm",
            step_index=index,
            recomputed=gradient_norm,
            recorded=recorded.get("gradient_norm"),
        )


def _verify_parents(
    *,
    index: int,
    write: dict[str, Any],
    predecessor_write_id: str,
    coupling_write_id: str,
    by_id: dict[str, dict[str, Any]],
) -> None:
    parents = write.get("data_parents")
    if not isinstance(parents, list) or len(parents) != 2:
        _reject(2, "successor write does not carry exactly two data parents", step_index=index)
    roles = {}
    for parent in parents:
        if not isinstance(parent, dict) or set(parent) != {"role", "read_event_id"}:
            _reject(2, "data parent is not a read receipt reference", step_index=index)
        roles[parent["role"]] = parent["read_event_id"]
    if set(roles) != {"previous_state", "coupling"}:
        _reject(2, "successor write has the wrong data-parent roles", step_index=index, roles=sorted(roles))
    predecessor_read = by_id.get(roles["previous_state"])
    coupling_read = by_id.get(roles["coupling"])
    for read_event, label in ((predecessor_read, "previous_state"), (coupling_read, "coupling")):
        if read_event is None or read_event.get("kind") != "state_read":
            _reject(2, f"{label} data parent does not resolve to a read event", step_index=index)
        if read_event.get("index", -1) >= write.get("index", -1):
            _reject(2, f"{label} read does not precede its write", step_index=index)
    if predecessor_read["payload"].get("source_write_event_id") != predecessor_write_id:
        _reject(
            2,
            "successor is not parented on a read of its immediate predecessor",
            step_index=index,
            sourced=predecessor_read["payload"].get("source_write_event_id"),
            expected=predecessor_write_id,
        )
    if predecessor_read["payload"].get("key") != SUBSTRATE_STEP_KEY:
        _reject(2, "previous_state read does not read the step cell", step_index=index)
    if coupling_read["payload"].get("source_write_event_id") != coupling_write_id:
        _reject(
            2,
            "coupling read does not source the immutable coupling initialization",
            step_index=index,
        )
    if coupling_read["payload"].get("key") != SUBSTRATE_COUPLING_KEY:
        _reject(2, "coupling read does not read the coupling cell", step_index=index)


def two_stage_replay(record: dict[str, Any]) -> dict[str, Any]:
    """Return an explicit verdict; never raise for a rejected record."""

    try:
        trace = extract_trace(record)
        regenerated = stage_one(record, trace)
        outcome = stage_two(trace, regenerated)
    except CausalReplayRejection as rejection:
        return {
            "replay_id": REPLAY_ID,
            "accepted": False,
            "rejected_at_stage": rejection.stage,
            "reason": rejection.reason,
            "detail": rejection.detail,
        }
    steps = [write["payload"]["value"] for write in trace["step_writes"]]
    trajectory_core = u1_causal_seam.trajectory_digest_core(
        config=regenerated["config"],
        rng_algorithm_id=KeyedRNGFactory.algorithm_id,
        coupling_descriptor=regenerated["coupling_descriptor"],
        phase_descriptor=regenerated["phase_descriptor"],
        coupling_cell=regenerated["coupling_cell"],
        steps=steps,
    )
    from rig import canonical_bytes, sha256_bytes  # local: keeps the import surface honest

    return {
        "replay_id": REPLAY_ID,
        "accepted": True,
        "rejected_at_stage": None,
        "reason": "",
        "detail": outcome,
        "trajectory_sha256": sha256_bytes(canonical_bytes(trajectory_core)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", help="path to a raw causal record or a rig trace record")
    arguments = parser.parse_args()
    payload = json.loads(Path(arguments.record).read_text(encoding="utf-8"))
    record = payload.get("rig_record", payload)
    verdict = two_stage_replay(record)
    print(json.dumps(verdict, allow_nan=False, indent=2, sort_keys=True))
    return 0 if verdict["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
