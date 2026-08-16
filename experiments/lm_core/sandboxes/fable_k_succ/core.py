"""Mechanics for the frozen Fable Lane-A V4 calibration.

Importing this module never initializes a random generator.  The confirmatory
cohort is entered only by :func:`execute_cohort` after the CLI has validated
the environment and created a new output directory.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable

import numpy as np


CONFIG_SHA256 = "6506209ae551332439c65b4e50f4e506807a8ffb3762e27088b999fd7eb43b8b"
CONFIG_BYTES = 18_253


class LaneError(RuntimeError):
    """A fail-closed contract violation."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_frozen_config(path: Path) -> tuple[dict[str, Any], bytes]:
    raw = path.read_bytes()
    if len(raw) != CONFIG_BYTES or sha256_bytes(raw) != CONFIG_SHA256:
        raise LaneError("INVALID-CONFIG: Lane A V4 bytes do not match the frozen identity")
    try:
        config = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise LaneError(f"INVALID-CONFIG: {exc}") from exc
    if config.get("schema") != "fable-successor-lane-a-config-v4":
        raise LaneError("INVALID-CONFIG: wrong schema")
    return config, raw


def seed_pair(namespace: str, unit: int, role: str, attempt: int, counter: int = 0) -> int:
    text = f"{namespace}\0A\0unit={unit}\0scope=PAIR\0role={role}\0attempt={attempt}\0counter={counter}"
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big") & 0x7FFF_FFFF_FFFF_FFFF


def seed_direction(namespace: str, unit: int, direction: str, role: str,
                   attempt: int = 0, counter: int = 0) -> int:
    text = (f"{namespace}\0A\0unit={unit}\0scope=DIRECTION\0direction={direction}"
            f"\0role={role}\0attempt={attempt}\0counter={counter}")
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big") & 0x7FFF_FFFF_FFFF_FFFF


def seed_arm(namespace: str, unit: int, arm_id: str, role: str,
             attempt: int, counter: int) -> int:
    text = (f"{namespace}\0A\0unit={unit}\0scope=ARM\0arm={arm_id}"
            f"\0role={role}\0attempt={attempt}\0counter={counter}")
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big") & 0x7FFF_FFFF_FFFF_FFFF


def wrap(values: np.ndarray | float) -> np.ndarray:
    return np.angle(np.exp(1j * np.asarray(values, dtype=np.float64)))


def flow(theta: np.ndarray, coupling: np.ndarray) -> np.ndarray:
    """F_i = sum_j K_ij sin(theta_j - theta_i)."""
    return np.sum(coupling * np.sin(theta[None, :] - theta[:, None]), axis=1)


def template(config: dict[str, Any], label: str) -> np.ndarray:
    phases = config["physical_path"][f"{label}_group_phases"]
    result = np.empty(12, dtype=np.float64)
    for phase, group in zip(phases, config["physical_path"]["groups"], strict=True):
        result[np.asarray(group)] = phase
    return result


def base_coupling(config: dict[str, Any]) -> np.ndarray:
    physical = config["physical_path"]
    groups = physical["groups"]
    group_of = {node: group_id for group_id, group in enumerate(groups) for node in group}
    coupling = np.empty((12, 12), dtype=np.float64)
    for i in range(12):
        for j in range(12):
            if i == j:
                coupling[i, j] = physical["diagonal_K"]
            elif group_of[i] == group_of[j]:
                coupling[i, j] = physical["within_group_K"]
            else:
                coupling[i, j] = physical["between_group_K"]
    return coupling


def classify(theta: np.ndarray, config: dict[str, Any]) -> str | None:
    if theta.shape != (12,) or not np.isfinite(theta).all():
        return None
    resultants = []
    for group in config["physical_path"]["groups"]:
        resultants.append(np.mean(np.exp(1j * theta[np.asarray(group)])))
    cutoff = config["classifier"]["undefined_resultant_cutoff"]
    if any(not np.isfinite(z.real) or not np.isfinite(z.imag) or abs(z) < cutoff
           for z in resultants):
        return None
    psi = np.angle(np.asarray(resultants))
    edges = np.asarray([
        wrap(psi[1] - psi[0]),
        wrap(psi[2] - psi[1]),
        wrap(psi[0] - psi[2]),
    ])
    tolerance = config["classifier"]["tolerance_radians"]
    if not np.all(np.abs(np.abs(edges) - 2 * np.pi / 3) <= tolerance):
        return None
    if np.all(edges > 0):
        return "plus"
    if np.all(edges < 0):
        return "minus"
    return None


def euler_step(theta: np.ndarray, coupling: np.ndarray, dt: float,
               sigma: float = 0.0, noise: np.ndarray | None = None,
               target: np.ndarray | None = None, drive: float = 0.0) -> np.ndarray:
    velocity = flow(theta, coupling)
    if target is not None:
        velocity = velocity + drive * np.sin(target - theta)
    if noise is None:
        noise = np.zeros_like(theta)
    return wrap(theta + dt * velocity + math.sqrt(dt) * sigma * noise)


def analytic_anchor(config: dict[str, Any]) -> dict[str, Any]:
    section = config["analytic_anchor"]
    theta = np.asarray(section["theta_initial"], dtype=np.float64)
    rows = []
    for row in section["rows"]:
        coupling = np.zeros((2, 2), dtype=np.float64)
        coupling[0, 1] = row["K_01"]
        coupling[1, 0] = row["K_10"]
        velocity = flow(theta, coupling)
        mobile = row["mobile_node"]
        anchor = row["anchored_node"]
        observed_next = euler_step(theta, coupling, section["dt"])
        observed_velocity = float(wrap(observed_next[mobile] - theta[mobile]) / section["dt"])
        expected_velocity = float(coupling[mobile, anchor] * math.sin(theta[anchor] - theta[mobile]))
        error = float(wrap(theta[anchor] - theta[mobile]))
        contraction = error * (-observed_velocity)
        residual = abs(observed_velocity - expected_velocity)
        relaxed = theta.copy()
        for _ in range(section["relaxation_steps"]):
            relaxed = euler_step(relaxed, coupling, section["dt"])
            relaxed[anchor] = theta[anchor]
        relaxed_abs_error = abs(float(wrap(relaxed[anchor] - relaxed[mobile])))
        passed = (
            row["expected_mobile_velocity_sign"] * observed_velocity
            >= section["mobile_velocity_signed_margin_min"]
            and contraction <= -section["distance_contraction_signed_margin_min"]
            and residual <= section["closed_form_residual_max"]
            and abs(velocity[anchor]) <= section["closed_form_residual_max"]
        )
        rows.append({"id": row["id"], "mobile_velocity": observed_velocity,
                     "distance_contraction": contraction,
                     "closed_form_residual": residual,
                     "relaxed_abs_wrapped_error": relaxed_abs_error,
                     "passed": bool(passed)})
    return {"rows": rows, "passed": all(row["passed"] for row in rows)}


def analytic_fold_matrix(config: dict[str, Any]) -> dict[str, Any]:
    section = config["analytic_fold_matrix"]
    theta = np.asarray(section["theta_initial"], dtype=np.float64)
    base = np.asarray([[0.0, section["base_K_offdiagonal"]],
                       [section["base_K_offdiagonal"], 0.0]])
    trace = np.asarray([[0.0, section["antisymmetric_trace_01"]],
                        [section["antisymmetric_trace_10"], 0.0]])
    base_velocity = flow(theta, base)
    rows = []
    for row in section["rows"]:
        overlay = trace.T if row["transpose"] else trace
        unclamped = base + row["fold_sign"] * section["bias"] * overlay
        coupling = np.clip(unclamped, *section["clamp_bounds"])
        clamped_edges = int(np.count_nonzero(coupling != unclamped))
        delta = flow(theta, coupling) - base_velocity
        # Independently expanded two-node closed form.
        phase01 = math.sin(theta[1] - theta[0])
        expected = np.asarray([coupling[0, 1] * phase01 - base[0, 1] * phase01,
                               coupling[1, 0] * -phase01 - base[1, 0] * -phase01])
        residual = float(np.max(np.abs(delta - expected)))
        common = float(np.mean(delta))
        relative = float(delta[1] - delta[0])
        margins = [
            row["expected_responder_delta_sign_node0"] * delta[0],
            row["expected_responder_delta_sign_node1"] * delta[1],
        ]
        passed = (
            clamped_edges == 0
            and min(margins) >= section["responder_delta_signed_margin_min"]
            and row["expected_common_mode_sign"] * common >= section["common_mode_signed_margin_min"]
            and abs(relative - row["expected_relative_phase_velocity_delta"])
            <= section["relative_phase_velocity_delta_abs_max"]
            and residual <= section["closed_form_residual_max"]
        )
        rows.append({"id": row["id"], "delta_velocity": delta.tolist(),
                     "common_mode_delta": common,
                     "relative_phase_velocity_delta": relative,
                     "closed_form_residual": residual, "clamped_edges": clamped_edges,
                     "passed": bool(passed)})
    return {"rows": rows, "passed": all(row["passed"] for row in rows)}


def rust_fixture(fixture: dict[str, Any], common: dict[str, Any]) -> dict[str, Any]:
    src = fixture["src"]
    dst = fixture["dst"]
    previous = fixture["prev"]
    current = fixture["cur"]
    values = np.asarray(fixture["initial"], dtype=np.float64) * (1.0 - common["decay"])
    changed = [i for i in range(fixture["n_active"]) if previous[i] != current[i]]
    fired_indices: list[int] = []
    for mover in changed:
        for edge, (i, j) in enumerate(zip(src, dst, strict=True)):
            if i == mover and current[j] == current[mover]:
                values[edge] = min(common["k_succ_max"], values[edge] + common["eta"])
                fired_indices.append(edge)
    fired_edges = [f"{src[e]}->{dst[e]}" for e in fired_indices]
    tolerance = common["numeric_tolerance"]
    asymmetry = 0.0
    if "antisymmetric_norm_max" in fixture:
        matrix = np.zeros((fixture["n_active"], fixture["n_active"]), dtype=np.float64)
        for value, i, j in zip(values, src, dst, strict=True):
            matrix[i, j] = value
        asymmetry = float(np.linalg.norm(0.5 * (matrix - matrix.T)))
    passed = (
        len(changed) == fixture["transitions"]
        and len(fired_indices) == fixture["fired"]
        and fired_edges == fixture["fired_edges"]
        and np.allclose(values, fixture["final"], atol=tolerance, rtol=0.0)
        and asymmetry <= fixture.get("antisymmetric_norm_max", math.inf)
    )
    return {"id": fixture["id"], "transitions": len(changed), "fired": len(fired_indices),
            "fired_edges": fired_edges, "final": values.tolist(),
            "antisymmetric_norm": asymmetry, "passed": bool(passed)}


def qualify(config: dict[str, Any]) -> dict[str, Any]:
    anchors = analytic_anchor(config)
    folds = analytic_fold_matrix(config)
    fixtures = [rust_fixture(row, config["rust_common"]) for row in config["rust_fixtures"]]
    rust_passed = all(row["passed"] for row in fixtures)
    return {"analytic_anchor": anchors, "analytic_fold_matrix": folds,
            "rust_fixtures": fixtures, "rust_passed": rust_passed,
            "passed": bool(anchors["passed"] and folds["passed"] and rust_passed)}


def environment_record(config: dict[str, Any]) -> dict[str, Any]:
    required = config["environment"]
    commands = {}
    for name in ("rustc", "cargo"):
        try:
            commands[name] = subprocess.run([name, "--version"], check=False, text=True,
                                             stdout=subprocess.PIPE,
                                             stderr=subprocess.STDOUT).stdout.strip()
        except OSError as exc:
            commands[name] = f"ERROR:{exc}"
    observed = {
        "python": f"{platform.python_implementation()} {platform.python_version()}",
        "numpy": np.__version__,
        "float": "IEEE-754 binary64" if np.finfo(np.float64).bits == 64 else "UNKNOWN",
        "rng": "numpy.random.Generator(PCG64)",
        "rustc": commands["rustc"].removeprefix("rustc "),
        "cargo": commands["cargo"].removeprefix("cargo "),
    }
    expected = {key: required[key] for key in observed}
    mismatches = {key: {"expected": expected[key], "observed": observed[key]}
                  for key in observed if observed[key] != expected[key]}
    return {"expected": expected, "observed": observed, "mismatches": mismatches,
            "passed": not mismatches}


def generate_path(config: dict[str, Any], direction: str, offsets: np.ndarray,
                  noise: np.ndarray) -> tuple[np.ndarray, dict[str, Any]]:
    physical = config["physical_path"]
    source, target = (("plus", "minus") if direction == "FWD" else ("minus", "plus"))
    coupling = base_coupling(config)
    theta = wrap(template(config, source) + physical["initial_offset_sd"] * offsets)
    for _ in range(physical["initial_settle_steps"]):
        theta = euler_step(theta, coupling, physical["dt"])
    start = theta.copy()
    retained = [start]
    last_labels: list[str | None] = []
    target_template = template(config, target)
    for step in range(1, physical["drive_steps"] + physical["release_steps"] + 1):
        theta = euler_step(theta, coupling, physical["dt"], physical["path_sigma"],
                           noise[step - 1], target_template if step <= physical["drive_steps"] else None,
                           physical["drive_epsilon"])
        if step > physical["drive_steps"] + physical["release_steps"] - 100:
            last_labels.append(classify(theta, config))
        if step % 2 == 0:
            retained.append(theta.copy())
    start_label = classify(start, config)
    final_label = classify(theta, config)
    finite = bool(np.isfinite(retained).all())
    accepted = (start_label == source and final_label == target
                and sum(label == target for label in last_labels) >= 90
                and finite)
    return np.asarray(retained), {"source": source, "target": target,
                                  "start_label": start_label, "final_label": final_label,
                                  "all_states_finite": finite,
                                  "stable_target_steps": sum(label == target for label in last_labels),
                                  "accepted": bool(accepted)}


def write_buffer(paths: Iterable[np.ndarray], kernel_sign: int, config: dict[str, Any],
                 endpoint_only: bool = False) -> np.ndarray:
    rule = config["python_write"]
    buffer = np.zeros((12, 12), dtype=np.float64)
    for path in paths:
        pairs = [(path[0], path[-1])] if endpoint_only else zip(path[:-1], path[1:], strict=True)
        for now, nxt in pairs:
            movement = float(np.mean(np.abs(wrap(nxt - now))))
            if movement < rule["movement_threshold"]:
                continue
            buffer *= 1.0 - rule["decay_per_processed_pair"]
            kernel = np.clip(kernel_sign * np.sin(nxt[None, :] - now[:, None]), 0.0, None)
            buffer += rule["eta"] * kernel * movement
        np.fill_diagonal(buffer, 0.0)
    return buffer


def antisymmetric(matrix: np.ndarray) -> np.ndarray:
    return 0.5 * (matrix - matrix.T)


def cosine(left: np.ndarray, right: np.ndarray) -> float:
    denominator = float(np.linalg.norm(left) * np.linalg.norm(right))
    return float(np.sum(left * right) / denominator) if denominator else math.nan


def shuffled_path(path: np.ndarray, permutation: np.ndarray) -> np.ndarray:
    increments = wrap(path[1:] - path[:-1])
    rebuilt = np.empty_like(path)
    rebuilt[0] = path[0]
    for index, increment in enumerate(increments[permutation], start=1):
        rebuilt[index] = wrap(rebuilt[index - 1] + increment)
    return rebuilt


def replay_counts(config: dict[str, Any], coupling: np.ndarray, initial: np.ndarray,
                  noise: np.ndarray, source: str, target: str) -> dict[str, int | float]:
    section = config["python_replay"]
    theta = initial.copy()
    source_count = target_count = unlabeled = 0
    for row in noise:
        theta = euler_step(theta, coupling, section["dt"], section["sigma"], row)
        label = classify(theta, config)
        if label == source:
            source_count += 1
        elif label == target:
            target_count += 1
        else:
            unlabeled += 1
    denominator = source_count + target_count
    residence = target_count / denominator if denominator else math.nan
    return {"source": source_count, "target": target_count, "unlabeled": unlabeled,
            "target_residence": residence, "unlabeled_fraction": unlabeled / len(noise)}


def _settled_replay_initial(config: dict[str, Any], source: str, offsets: np.ndarray) -> np.ndarray:
    theta = wrap(template(config, source) + 0.05 * offsets)
    coupling = base_coupling(config)
    for _ in range(400):
        theta = euler_step(theta, coupling, config["python_replay"]["dt"])
    return theta


def execute_cohort(config: dict[str, Any]) -> tuple[dict[str, Any], dict[str, np.ndarray], list[dict[str, Any]]]:
    """Spend the frozen cohort exactly once. Caller owns the one-shot boundary."""
    namespace = config["seed_schedule"]["namespace"]
    base = base_coupling(config)
    unit_results: list[dict[str, Any]] = []
    events: list[dict[str, Any]] = []
    raw_paths: dict[str, np.ndarray] = {}
    raw_buffers: dict[str, np.ndarray] = {}
    raw_counts: dict[str, np.ndarray] = {}

    for unit in config["seed_schedule"]["unit_ids"]:
        accepted: dict[str, list[np.ndarray]] = {"FWD": [], "REV": []}
        for attempt in range(config["physical_path"]["attempts_per_direction_per_unit"]):
            offsets = np.random.Generator(np.random.PCG64(
                seed_pair(namespace, unit, "initial_offset", attempt))).standard_normal(12)
            noise = np.random.Generator(np.random.PCG64(
                seed_pair(namespace, unit, "path_noise", attempt))).standard_normal((1200, 12))
            for direction in ("FWD", "REV"):
                path, audit = generate_path(config, direction, offsets, noise)
                events.append({"event": "path_attempt", "unit": unit, "attempt": attempt,
                               "direction": direction, **audit})
                if audit["accepted"] and len(accepted[direction]) < 10:
                    accepted[direction].append(path)
        enough_paths = all(len(accepted[d]) == 10 for d in ("FWD", "REV"))
        unit_row: dict[str, Any] = {"unit_id": unit,
                                    "accepted_paths": {d: len(accepted[d]) for d in accepted},
                                    "path_sufficient": enough_paths,
                                    "controls": {}, "alignments": {}, "arms": {}}
        if not enough_paths:
            unit_row["eligible"] = False
            unit_row["failure"] = "PATH-INSUFFICIENT"
            unit_results.append(unit_row)
            continue
        for direction in ("FWD", "REV"):
            raw_paths[f"u{unit}_{direction}_paths"] = np.asarray(accepted[direction])
            for kernel_sign in (1, -1):
                key = f"{direction}_K{'P' if kernel_sign == 1 else 'N'}"
                path_buffer = write_buffer(accepted[direction], kernel_sign, config)
                endpoint_buffer = write_buffer(accepted[direction], kernel_sign, config, endpoint_only=True)
                raw_buffers[f"u{unit}_{key}_path"] = path_buffer
                raw_buffers[f"u{unit}_{key}_endpoint"] = endpoint_buffer
                path_norm = float(np.linalg.norm(antisymmetric(path_buffer)))
                endpoint_norm = float(np.linalg.norm(antisymmetric(endpoint_buffer)))
                nomotion = write_buffer([np.repeat(path[:1], 601, axis=0)
                                         for path in accepted[direction]], kernel_sign, config)
                shuffled_cosines = []
                for shuffle_ordinal in range(32):
                    shuffled = []
                    for path_ordinal, path in enumerate(accepted[direction]):
                        permutation = np.random.Generator(np.random.PCG64(seed_arm(
                            namespace, unit, "A_CTL_SHUFFLE", "shuffle_permutation",
                            path_ordinal, shuffle_ordinal))).permutation(600)
                        shuffled.append(shuffled_path(path, permutation))
                    shuffled_buffer = write_buffer(shuffled, kernel_sign, config)
                    shuffled_cosines.append(abs(cosine(antisymmetric(shuffled_buffer),
                                                       antisymmetric(path_buffer))))
                unit_row["controls"][key] = {
                    "path_antisymmetric_norm": path_norm,
                    "nomotion_antisymmetric_norm": float(np.linalg.norm(antisymmetric(nomotion))),
                    "endpoint_ratio": endpoint_norm / path_norm if path_norm else math.inf,
                    "shuffle_abs_cosine_median": float(np.nanmedian(shuffled_cosines)),
                    "shuffle_abs_cosine_max": float(np.nanmax(shuffled_cosines)),
                }
        for kernel_sign in (1, -1):
            kp = "KP" if kernel_sign == 1 else "KN"
            alignment = cosine(antisymmetric(raw_buffers[f"u{unit}_FWD_{kp}_path"]),
                               antisymmetric(raw_buffers[f"u{unit}_REV_{kp}_path"]))
            unit_row["alignments"][kp] = alignment

        for direction in ("FWD", "REV"):
            source, target = (("plus", "minus") if direction == "FWD" else ("minus", "plus"))
            offsets = np.random.Generator(np.random.PCG64(seed_direction(
                namespace, unit, direction, "replay_initial_offset"))).standard_normal(12)
            noise = np.random.Generator(np.random.PCG64(seed_direction(
                namespace, unit, direction, "replay_noise"))).standard_normal((60000, 12))
            initial = _settled_replay_initial(config, source, offsets)
            baseline = replay_counts(config, base, initial, noise, source, target)
            raw_counts[f"u{unit}_{direction}_baseline"] = np.asarray([
                baseline["source"], baseline["target"], baseline["unlabeled"]])
            for arm in (row for row in config["arm_manifest"] if row["direction"] == direction):
                kp = "KP" if arm["kernel_sign"] == 1 else "KN"
                buffer = raw_buffers[f"u{unit}_{direction}_{kp}_path"]
                overlay = antisymmetric(buffer.T if arm["transpose"] else buffer)
                effective = base + arm["fold_sign"] * overlay
                counts = replay_counts(config, effective, initial, noise, source, target)
                difference = ((2 * counts["target_residence"] - 1)
                              - (2 * baseline["target_residence"] - 1))
                passed = (arm["expected_sign_D"] * difference
                          >= config["python_replay"]["expected_signed_margin_min"]
                          and counts["unlabeled_fraction"]
                          <= config["python_replay"]["unlabeled_fraction_max"])
                unit_row["arms"][arm["id"]] = {**counts, "D_arm": difference,
                                                  "expected_sign": arm["expected_sign_D"],
                                                  "passed": bool(passed)}
                raw_counts[f"u{unit}_{arm['id']}"] = np.asarray([
                    counts["source"], counts["target"], counts["unlabeled"]])

        controls_pass = all(
            row["path_antisymmetric_norm"] >= config["python_write"]["path_antisymmetric_norm_min"]
            and row["nomotion_antisymmetric_norm"] <= 1e-12
            and row["endpoint_ratio"] <= 0.10
            and row["shuffle_abs_cosine_median"] <= 0.20
            and row["shuffle_abs_cosine_max"] <= 0.50
            for row in unit_row["controls"].values())
        alignments_pass = all(value <= config["python_write"]["forward_reverse_cosine_max_each_eligible_unit"]
                              for value in unit_row["alignments"].values())
        arms_pass = all(row["passed"] for row in unit_row["arms"].values())
        # Eligibility is fixed by path sufficiency. Gate failures remain failures;
        # they may not be hidden by removing the unit from the denominator.
        unit_row["eligible"] = True
        unit_row["controls_passed"] = bool(controls_pass)
        unit_row["alignments_passed"] = bool(alignments_pass)
        unit_row["arms_passed"] = bool(arms_pass)
        unit_results.append(unit_row)

    eligible = [row for row in unit_results if row.get("eligible")]
    medians = {}
    for kp in ("KP", "KN"):
        medians[kp] = float(np.median([row["alignments"][kp] for row in eligible])) if eligible else math.nan
    python_passed = (
        len(eligible) >= 8
        and all(row["controls_passed"] and row["alignments_passed"] for row in eligible)
        and all(row["arms_passed"] for row in eligible)
        and all(value <= config["python_write"]["forward_reverse_cosine_median_max"]
                for value in medians.values())
    )
    result = {"eligible_units": len(eligible), "alignment_medians": medians,
              "python_status": "CALIBRATED" if python_passed else "UNRESOLVED",
              "units": unit_results}
    raw = {**raw_paths, **raw_buffers, **raw_counts}
    return result, raw, events
