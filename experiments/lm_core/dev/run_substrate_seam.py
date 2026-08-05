#!/usr/bin/env python3
"""Run the preregistered SUBSTRATE-seam development-lane battery.

Every configuration below is fixed by `SUBSTRATE_SEAM_PREREG.md`, which was
written and committed before this script produced a number.  This script does
not tune anything: it runs, evaluates the preregistered acceptance test, and
writes the raw per-step trace to `substrate_seam_results.json`.

Development lane only.  No claim, capability credit, packet promotion, rung
credit, or evidence-ledger entry follows from any output of this script.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
LM_CORE = HERE.parent
sys.path.insert(0, str(LM_CORE))

from rig import (  # noqa: E402
    KeyedRNGFactory,
    LivingMindRig,
    RigConfig,
    RigError,
    SUBSTRATE_PLAN_KEY,
    SUBSTRATE_STEP_KEY,
    current_implementation_identity,
    current_runtime_identity,
)
from adapters.u1_substrate_seam import seam_identity  # noqa: E402


PREREG_PATH = HERE / "SUBSTRATE_SEAM_PREREG.md"
RESULTS_PATH = HERE / "substrate_seam_results.json"

# --- preregistered constants (SUBSTRATE_SEAM_PREREG.md sections 3 and 4) ---
NODES = 8
ARM = "substrate_seam"
ACCEPTANCE_SEEDS = (1729, 20260805, 104729)
ACCEPTANCE_STEP_SIZE = 0.01
ACCEPTANCE_STEP_COUNT = 1200
MONOTONICITY_RELATIVE_TOLERANCE = 1e-12
FINAL_GRADIENT_NORM_MAX = 1e-8
NC_A = {
    "id": "NC-A",
    "root_seed": 1729,
    "step_size": 0.01,
    "step_count": 1200,
    "direction": "ascend",
    "allow_unstable_step": False,
    "must_violate_monotonicity": True,
}
NC_B = {
    "id": "NC-B",
    "root_seed": 1729,
    "step_size": 2.5,
    "step_count": 200,
    "direction": "descend",
    "allow_unstable_step": True,
    "must_violate_monotonicity": False,
}


def build_config(
    *, root_seed: int, step_size: float, step_count: int, direction: str, allow: bool
) -> RigConfig:
    return RigConfig(
        root_seed=root_seed,
        enabled_organs=("BODY",),
        steps=1,
        replicate=0,
        arm=ARM,
        body_backend="u1_reciprocal_drift",
        substrate_nodes=NODES,
        substrate_step_size=step_size,
        substrate_step_count=step_count,
        substrate_direction=direction,
        substrate_allow_unstable_step=allow,
    )


def cli_record_sha256(config: RigConfig) -> str:
    """Fresh-process determinism check through the documented CLI."""

    values = config.as_dict()
    command = [
        sys.executable,
        str(LM_CORE / "rig.py"),
        "--root-seed", str(values["root_seed"]),
        "--steps", str(values["steps"]),
        "--replicate", str(values["replicate"]),
        "--arm", values["arm"],
        "--body-backend", values["body_backend"],
        "--substrate-nodes", str(values["substrate_nodes"]),
        "--substrate-step-size", repr(values["substrate_step_size"]),
        "--substrate-step-count", str(values["substrate_step_count"]),
        "--substrate-direction", values["substrate_direction"],
    ]
    for organ in values["enabled_organs"]:
        command.extend(["--enable", organ])
    if values["substrate_allow_unstable_step"]:
        command.append("--substrate-allow-unstable-step")
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    return json.loads(result.stdout)["record_sha256"]


def extract(record: dict[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    plan: dict[str, Any] | None = None
    steps: list[dict[str, Any]] = []
    for event in record["events"]:
        if event["kind"] != "state_write":
            continue
        if event["state_key"] == SUBSTRATE_PLAN_KEY:
            plan = event["payload"]["value"]
        elif event["state_key"] == SUBSTRATE_STEP_KEY:
            steps.append(event["payload"]["value"])
    if plan is None or not steps:
        raise RigError("the record contains no substrate seam trace")
    if [step["step_index"] for step in steps] != list(range(len(steps))):
        raise RigError("substrate step indices are not a contiguous run")
    return plan, steps


def monotonicity(steps: list[dict[str, Any]]) -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    max_increase = 0.0
    for previous, current in zip(steps, steps[1:]):
        before = previous["energy"]
        after = current["energy"]
        delta = after - before
        tolerance = MONOTONICITY_RELATIVE_TOLERANCE * max(1.0, abs(before), abs(after))
        if delta > max_increase:
            max_increase = delta
        if delta > tolerance:
            violations.append(
                {
                    "step_index": current["step_index"],
                    "energy_before": before,
                    "energy_after": after,
                    "delta": delta,
                    "tolerance": tolerance,
                }
            )
    return {
        "violation_count": len(violations),
        "max_energy_increase": max_increase,
        "first_violations": violations[:5],
        "non_increasing_within_tolerance": not violations,
    }


def run_case(case_id: str, config: RigConfig, *, check_determinism: bool) -> dict[str, Any]:
    record = LivingMindRig(config).run()
    plan, steps = extract(record)
    repeat_sha = LivingMindRig(config).run()["record_sha256"]
    fresh_process_sha = cli_record_sha256(config) if check_determinism else None
    return {
        "id": case_id,
        "config": config.as_dict(),
        "run_id": record["run_id"],
        "record_sha256": record["record_sha256"],
        "trace_sha256": record["trace_sha256"],
        "same_process_repeat_record_sha256": repeat_sha,
        "fresh_process_repeat_record_sha256": fresh_process_sha,
        "plan": plan,
        "step_size_over_max_stable_step": plan["step_size"] / plan["max_stable_step"],
        "initial_energy": steps[0]["energy"],
        "final_energy": steps[-1]["energy"],
        "initial_gradient_norm": steps[0]["gradient_norm"],
        "final_gradient_norm": steps[-1]["gradient_norm"],
        "initial_phase": steps[0]["phase"],
        "final_phase": steps[-1]["phase"],
        "monotonicity": monotonicity(steps),
        "steps": [
            {
                "step_index": step["step_index"],
                "energy": step["energy"],
                "gradient_norm": step["gradient_norm"],
            }
            for step in steps
        ],
    }


def main() -> int:
    acceptance: list[dict[str, Any]] = []
    for seed in ACCEPTANCE_SEEDS:
        config = build_config(
            root_seed=seed,
            step_size=ACCEPTANCE_STEP_SIZE,
            step_count=ACCEPTANCE_STEP_COUNT,
            direction="descend",
            allow=False,
        )
        acceptance.append(run_case(f"A-{seed}", config, check_determinism=True))

    controls: list[dict[str, Any]] = []
    for control in (NC_A, NC_B):
        config = build_config(
            root_seed=control["root_seed"],
            step_size=control["step_size"],
            step_count=control["step_count"],
            direction=control["direction"],
            allow=control["allow_unstable_step"],
        )
        case = run_case(control["id"], config, check_determinism=False)
        case["must_violate_monotonicity"] = control["must_violate_monotonicity"]
        case["violated_monotonicity"] = not case["monotonicity"][
            "non_increasing_within_tolerance"
        ]
        controls.append(case)

    by_id = {case["id"]: case for case in controls}
    t1 = all(case["monotonicity"]["non_increasing_within_tolerance"] for case in acceptance)
    t2 = all(case["final_gradient_norm"] <= FINAL_GRADIENT_NORM_MAX for case in acceptance)
    t3 = all(
        case["record_sha256"] == case["same_process_repeat_record_sha256"]
        == case["fresh_process_repeat_record_sha256"]
        for case in acceptance
    ) and len({case["run_id"] for case in acceptance}) == len(acceptance)
    t4 = by_id["NC-A"]["violated_monotonicity"]

    results = {
        "schema_version": 1,
        "kind": "lm_core_substrate_seam_development_results",
        "authority": "development_only_no_claim_or_rung_credit",
        "prereg": "experiments/lm_core/dev/SUBSTRATE_SEAM_PREREG.md",
        "prereg_sha256": hashlib.sha256(PREREG_PATH.read_bytes()).hexdigest(),
        "implementation": current_implementation_identity(),
        "runtime": current_runtime_identity(KeyedRNGFactory.algorithm_id),
        "seam": seam_identity(),
        "acceptance_criteria": {
            "monotonicity_relative_tolerance": MONOTONICITY_RELATIVE_TOLERANCE,
            "final_gradient_norm_max": FINAL_GRADIENT_NORM_MAX,
            "seeds": list(ACCEPTANCE_SEEDS),
            "step_size": ACCEPTANCE_STEP_SIZE,
            "step_count": ACCEPTANCE_STEP_COUNT,
            "nodes": NODES,
        },
        "acceptance_runs": acceptance,
        "negative_controls": controls,
        "verdicts": {
            "T1_energy_non_increasing_every_step": t1,
            "T2_final_gradient_norm_below_threshold": t2,
            "T3_deterministic_and_distinct_run_ids": t3,
            "T4_negative_control_NC_A_violates_monotonicity": t4,
        },
        "outcome": (
            "development_demonstration"
            if (t1 and t2 and t3 and t4)
            else "not_demonstrated"
        ),
    }
    RESULTS_PATH.write_text(
        json.dumps(results, allow_nan=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(results["verdicts"], indent=2, sort_keys=True))
    print(json.dumps({"outcome": results["outcome"]}, indent=2))
    for case in acceptance + controls:
        print(
            f"{case['id']:>12}  L={case['plan']['gradient_lipschitz_bound']:.6f}"
            f"  h/h_max={case['step_size_over_max_stable_step']:.6f}"
            f"  E0={case['initial_energy']:.12f}  Ef={case['final_energy']:.12f}"
            f"  |grad|f={case['final_gradient_norm']:.6e}"
            f"  violations={case['monotonicity']['violation_count']}"
            f"  max_increase={case['monotonicity']['max_energy_increase']:.6e}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
