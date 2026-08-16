#!/usr/bin/env python3
"""One-shot repository runner for the frozen Fable Lane B V3 cohort."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import sys
from pathlib import Path
from typing import Any

CONFIG_SHA = "54afa54a3aede273844d4769d481c8e86c262523f1637e7a86297cc0d1972d38"
CONFIG_PATH = "experiments/lm_core/sandboxes/fable_two_slot/lane_b_config_v3.json"
ENV_SHA = "42afa08fb7422a43966cd0904a6a238b74f188c7a4de7dfb79f6010865bc61be"
WINDS = (-1, 0, 1)
FWD = {-1: 0, 0: 1, 1: -1}
REV = {-1: 1, 0: -1, 1: 0}
UNLABELED = -99
OUTPUTS = ("LABEL.txt", "command.json", "config.json", "environment.json",
           "events.jsonl", "manifest.json", "nulls_and_failures.json",
           "raw_arrays.npz", "results.json", "summary.md")


def canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def seed_for(namespace: str, unit: int | str, scope: str, role: str, counter: int,
             arm: str | None = None, comparison: str | None = None) -> int:
    if scope == "SHARED":
        text = f"{namespace}\0B\0unit={unit}\0scope=SHARED\0role={role}\0counter={counter}"
    elif scope == "ARM" and arm is not None:
        text = f"{namespace}\0B\0unit={unit}\0scope=ARM\0arm={arm}\0role={role}\0counter={counter}"
    elif scope == "COMPARISON" and comparison is not None:
        text = f"{namespace}\0B\0unit=ALL\0scope=COMPARISON\0comparison={comparison}\0role={role}\0counter={counter}"
    else:
        raise ValueError("bad seed scope")
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big") & 0x7fffffffffffffff


def sign_p(successes: int, n: int = 10) -> float:
    return sum(math.comb(n, k) for k in range(successes, n + 1)) / 2**n


def holm(raw: dict[str, float]) -> dict[str, bool]:
    answer = {key: False for key in raw}
    open_gate = True
    for rank, (key, p) in enumerate(sorted(raw.items(), key=lambda x: (x[1], x[0])), 1):
        if open_gate and p <= 0.05 / (len(raw) + 1 - rank):
            answer[key] = True
        else:
            open_gate = False
    return answer


def read_winding(theta: Any, np: Any) -> int:
    q = float(np.angle(np.exp(1j * (np.roll(theta, -1) - theta))).sum() / (2*np.pi))
    rounded = int(round(q))
    return rounded if rounded in WINDS and abs(q-rounded) <= 0.25 else UNLABELED


def decode(phi: Any, candidates: Any, np: Any) -> int:
    scores = np.abs(np.mean(np.exp(1j*(phi[None, :] - candidates)), axis=1))
    ordered = np.sort(scores)
    return UNLABELED if float(ordered[-1]-ordered[-2]) <= 1e-12 else WINDS[int(np.argmax(scores))]


def relax1(theta: Any, steps: int, np: Any, target: Any | None = None) -> Any:
    for _ in range(steps):
        flow = np.sin(np.roll(theta, -1)-theta) + np.sin(np.roll(theta, 1)-theta)
        if target is not None:
            flow += 2.0*np.sin(target-theta)
        theta += 0.05*flow
    return theta


def kick(theta: Any, target: int, stars: dict[int, Any], np: Any) -> tuple[Any, int]:
    theta = relax1(theta, 500, np, stars[target])
    theta = relax1(theta, 400, np)
    return theta, read_winding(theta, np)


def relax2(phi: Any, coupling: Any, np: Any, code1: Any | None = None,
           code2: Any | None = None, strength2: float = 6.0, steps: int = 500) -> Any:
    for _ in range(steps):
        flow = (coupling*np.sin(phi[None, :]-phi[:, None])).sum(axis=1)
        if code1 is not None:
            flow[:10] += 6.0*np.sin(code1-phi[:10])
        if code2 is not None:
            flow[10:] += strength2*np.sin(code2-phi[10:])
        phi += 0.05*flow
    return phi


def rng(config: dict[str, Any], unit: int | str, scope: str, role: str, counter: int,
        np: Any, arm: str | None = None, comparison: str | None = None) -> Any:
    value = seed_for(config["seed_schedule"]["namespace"], unit, scope, role, counter,
                     arm, comparison)
    if value in (7, 17, 27):
        raise RuntimeError("excluded literal pilot seed collision")
    return np.random.Generator(np.random.PCG64(value))


def codes_for(config: dict[str, Any], unit: int, np: Any) -> Any:
    codes = np.empty((2, 3, 10))
    for slot in range(2):
        for wi, winding in enumerate(WINDS):
            offset = rng(config, unit, "SHARED", "code_offset", 3*slot+wi, np).uniform(0, 2*np.pi)
            codes[slot, wi] = 2*np.pi*{-1: 1, 0: 2, 1: 3}[winding]*np.arange(10)/10 + offset
    return codes


def initial1(config: dict[str, Any], unit: int, role: str, stars: dict[int, Any], np: Any) -> Any:
    noise = rng(config, unit, "SHARED", role, 0, np).standard_normal(6)
    return relax1(stars[0] + 0.05*noise, 400, np)


def weights(np: Any) -> Any:
    value = np.empty((20, 20))
    value[:10, :10], value[10:, 10:] = 1.0, 0.3
    value[:10, 10:], value[10:, :10] = 1.5, 1.5
    np.fill_diagonal(value, 0)
    return value


def learn(config: dict[str, Any], unit: int, arm: dict[str, Any], opportunity: int,
          coupling: Any, code1: Any, code2: Any, np: Any) -> tuple[Any, float, bool]:
    if arm["rule"] == "HEBB":
        gen = rng(config, unit, "ARM", "hebb_training_relax", opportunity, np, arm["id"])
        phi = gen.uniform(0, 2*np.pi, 20)
        jitter = gen.standard_normal(20)
        phi = relax2(phi, coupling, np, code1+0.1*jitter[:10],
                     code2+0.1*jitter[10:], 6.0, 500)
        proposal = coupling + 0.05*(weights(np)*(6*np.cos(phi[:, None]-phi[None, :]))-coupling)
    else:
        free = rng(config, unit, "ARM", "ep_free_relax", opportunity, np, arm["id"])
        free_phi = free.uniform(0, 2*np.pi, 20)
        free_phi = relax2(free_phi, coupling, np,
                          code1+0.1*free.standard_normal(10), None, 0.0, 500)
        nudge = rng(config, unit, "ARM", "ep_nudge_relax", opportunity, np, arm["id"])
        nudged_phi = nudge.uniform(0, 2*np.pi, 20)
        jitter = nudge.standard_normal(20)
        nudged_phi = relax2(nudged_phi, coupling, np, code1+0.1*jitter[:10],
                            code2+0.1*jitter[10:], 1.2, 500)
        proposal = (coupling + 0.05*weights(np)*
                    (np.cos(nudged_phi[:, None]-nudged_phi[None, :]) -
                     np.cos(free_phi[:, None]-free_phi[None, :]))/0.2 -
                    0.05*0.01*coupling)
    np.fill_diagonal(proposal, 0)
    asymmetry = float(np.max(np.abs(proposal-proposal.T)))
    proposal = (proposal+proposal.T)/2
    np.fill_diagonal(proposal, 0)
    return proposal, asymmetry, bool(np.array_equal(proposal, proposal.T))


def train(config: dict[str, Any], unit: int, arm: dict[str, Any], codes: Any,
          stars: dict[int, Any], np: Any) -> dict[str, Any]:
    coupling = np.zeros((20, 20))
    theta = initial1(config, unit, "training_n1_initial", stars, np)
    required = {"HEBB_1": 3, "EP_4": 12, "HEBB_SCRAMBLE_8": 24}[arm["dose"]]
    writes, asymmetries, exact, choices = 0, [], [], []
    for opportunity in range(required):
        previous = read_winding(theta, np)
        if arm["teach_map"] == "FWD":
            target = FWD[previous]
        elif arm["teach_map"] == "REV":
            target = REV[previous]
        else:
            choice = int(rng(config, unit, "ARM", "scrambled_target",
                             opportunity, np, arm["id"]).integers(0, 2))
            choices.append(choice)
            target = sorted(set(WINDS)-{previous})[choice]
        theta, live = kick(theta, target, stars, np)
        if live != target or live == previous:
            continue
        if arm["wires"] == "LIVE_LIVE":
            left, right = live, live
        elif arm["wires"] == "SWAPPED":
            left, right = live, previous
        else:
            left, right = previous, live
        coupling, asymmetry, symmetric = learn(
            config, unit, arm, opportunity, coupling,
            codes[0, WINDS.index(left)], codes[1, WINDS.index(right)], np)
        writes += 1
        asymmetries.append(asymmetry)
        exact.append(symmetric)
    return {"coupling": coupling, "writes": writes, "required": required,
            "asymmetry": max(asymmetries, default=0.0), "symmetric": all(exact),
            "choices": choices}


def query(config: dict[str, Any], unit: int, arm: dict[str, Any], ordinal: int,
          current: int, coupling: Any, codes: Any, np: Any,
          completion: bool = False) -> int:
    role = "completion_query_initial" if completion else "query_initial"
    gen = rng(config, unit, "SHARED", role, ordinal, np)
    phi = gen.uniform(0, 2*np.pi, 20)
    jitter = gen.standard_normal(10)
    if arm["wires"] == "SWAPPED":
        phi = relax2(phi, coupling, np, None,
                     codes[1, WINDS.index(current)]+0.1*jitter, 6.0, 800)
        return decode(phi[:10], codes[0], np)
    cue = FWD[current] if arm["wires"] == "CUE_PERM" else current
    phi = relax2(phi, coupling, np,
                 codes[0, WINDS.index(cue)]+0.1*jitter, None, 0.0, 800)
    return decode(phi[10:], codes[1], np)


def evaluate(config: dict[str, Any], unit: int, arm: dict[str, Any], coupling: Any,
             codes: Any, stars: dict[int, Any], np: Any) -> dict[str, Any]:
    theta = initial1(config, unit, "evaluation_n1_initial", stars, np)
    correct, reverse_correct, delivered, commands, decoded, choices = [], [], [], [], [], []
    for ordinal in range(30):
        current = read_winding(theta, np)
        if arm["wires"] == "RANDOM_DRIVE":
            choice = int(rng(config, unit, "ARM", "random_drive_target",
                             ordinal, np, arm["id"]).integers(0, 3))
            choices.append(choice)
            read = WINDS[choice]
        else:
            read = query(config, unit, arm, ordinal, current, coupling, codes, np)
        decoded.append(read)
        if read == UNLABELED:
            command = UNLABELED
            theta = relax1(theta, 400, np)
            post, delivery = read_winding(theta, np), False
        else:
            command = REV[read] if arm["wires"] == "ACT_PERM" else read
            theta, post = kick(theta, command, stars, np)
            delivery = post == command
        commands.append(command)
        delivered.append(delivery)
        expected = FWD[current] if arm["score_map"] == "FWD" else REV[current]
        correct.append(delivery and post == expected)
        reverse_correct.append(delivery and post == REV[current])
    completion = [] if arm["wires"] == "RANDOM_DRIVE" else [
        query(config, unit, arm, wi, winding, coupling, codes, np, True)
        for wi, winding in enumerate(WINDS)]
    return {"fidelity": sum(correct)/30, "reverse": sum(reverse_correct)/30,
            "correct": correct, "delivered": delivered, "commands": commands,
            "decoded": decoded, "choices": choices, "completion": completion}


def validate_config(c: dict[str, Any]) -> None:
    assert c["schema"] == "fable-successor-lane-b-config-v3"
    assert c["seed_schedule"]["unit_ids"] == list(range(10))
    assert c["pilot_exclusions"]["excluded_literal_seeds"] == [7, 17, 27]
    assert c["state_space"]["windings_order"] == [-1, 0, 1]
    assert c["n1"]["nodes"] == 6 and c["n1"]["dt"] == 0.05
    assert c["n1"]["teacher_steps"] == 500 and c["n1"]["release_steps"] == 400
    assert c["n2"]["total_nodes"] == 20 and c["n2"]["training_relax_steps"] == 500
    assert c["n2"]["query_relax_steps"] == 800
    assert c["learning"]["ep_inspired"]["certified"] is False
    assert [a["id"] for a in c["arm_manifest"]] == [
        "B_H_FWD", "B_E_FWD", "B_H_REV", "B_E_REV", "B_H_CUE", "B_E_CUE",
        "B_H_ACT", "B_E_ACT", "B_H_SCRAMBLE", "B_H_LIVELIVE",
        "B_E_LIVELIVE", "B_H_SWAP", "B_E_SWAP", "B_CTL_NOLEARN", "B_CTL_RANDOM"]
    assert len(c["comparison_manifest"]) == 6
    assert c["execution"]["executions_per_config"] == 1
    assert c["execution"]["retries"] == 0


def preflight(reason: str, code: int = 125) -> int:
    print(canonical({"schema": "fable-two-slot-candidate-preflight-v1",
                     "passed": False, "reason": reason, "exit_code": code}))
    return code


def output_path(value: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        raise ValueError("output_path_must_be_repository_relative")
    root = Path.cwd().resolve()
    resolved = (root / path).resolve()
    if root != resolved and root not in resolved.parents:
        raise ValueError("output_path_escapes_repository")
    if resolved.exists():
        raise ValueError("output_path_already_exists")
    return resolved


def environment(np: Any) -> dict[str, Any]:
    required = {"FLOAT_MODEL": "IEEE-754 binary64", "LANG": "C", "LC_ALL": "C",
                "NUMPY_VERSION": "2.2.6", "PYTHONHASHSEED": "0",
                "PYTHONNOUSERSITE": "1", "PYTHON_IMPLEMENTATION": "CPython",
                "PYTHON_VERSION": "3.12.11",
                "RNG": "numpy.random.Generator(PCG64)", "TZ": "UTC"}
    observed = {"FLOAT_MODEL": "IEEE-754 binary64" if
                sys.float_info.radix == 2 and sys.float_info.mant_dig == 53 else "other",
                "LANG": os.environ.get("LANG", ""), "LC_ALL": os.environ.get("LC_ALL", ""),
                "NUMPY_VERSION": np.__version__,
                "PYTHONHASHSEED": os.environ.get("PYTHONHASHSEED", ""),
                "PYTHONNOUSERSITE": os.environ.get("PYTHONNOUSERSITE", ""),
                "PYTHON_IMPLEMENTATION": platform.python_implementation(),
                "PYTHON_VERSION": platform.python_version(),
                "RNG": "numpy.random.Generator(PCG64)", "TZ": os.environ.get("TZ", "")}
    mismatch = {k: {"required": v, "observed": observed[k]}
                for k, v in required.items() if observed[k] != v}
    return {"schema": "fable-two-slot-environment-receipt-v1",
            "environment_sha256": ENV_SHA, "required": required,
            "observed": observed, "mismatches": mismatch, "passed": not mismatch}


def write_json(path: Path, value: Any) -> None:
    path.write_text(canonical(value)+"\n")


def event(path: Path, name: str, **fields: Any) -> None:
    with path.open("a") as handle:
        handle.write(canonical({"event": name, **fields})+"\n")
        handle.flush()
        os.fsync(handle.fileno())


def execute(c: dict[str, Any], config_bytes: bytes, out: Path,
            env: dict[str, Any], np: Any) -> str:
    arms = c["arm_manifest"]
    ids = [a["id"] for a in arms]
    ix = {name: i for i, name in enumerate(ids)}
    shape = (len(ids), 10)
    fidelity = np.full(shape, np.nan)
    reverse = np.full(shape, np.nan)
    correct = np.zeros(shape+(30,), dtype=bool)
    delivered = np.zeros(shape+(30,), dtype=bool)
    commands = np.full(shape+(30,), UNLABELED, dtype=np.int8)
    decoded = np.full(shape+(30,), UNLABELED, dtype=np.int8)
    completion = np.full(shape+(3,), UNLABELED, dtype=np.int8)
    writes = np.zeros(shape, dtype=np.int16)
    required = np.zeros(shape, dtype=np.int16)
    asymmetry = np.zeros(shape)
    symmetric = np.ones(shape, dtype=bool)
    random_choices = np.full((10, 30), -1, dtype=np.int8)
    scramble_choices = np.full((10, 24), -1, dtype=np.int8)
    stars = {w: 2*np.pi*w*np.arange(6)/6 for w in WINDS}
    artifacts: dict[tuple[int, str], Any] = {}

    for unit in range(10):
        codes = codes_for(c, unit, np)
        for arm in arms:
            ai = ix[arm["id"]]
            if arm["artifact"] == "train":
                trained = train(c, unit, arm, codes, stars, np)
                coupling = trained["coupling"]
                artifacts[unit, arm["id"]] = coupling.copy()
                writes[ai, unit], required[ai, unit] = trained["writes"], trained["required"]
                asymmetry[ai, unit], symmetric[ai, unit] = (
                    trained["asymmetry"], trained["symmetric"])
                if arm["id"] == "B_H_SCRAMBLE":
                    scramble_choices[unit] = trained["choices"]
            elif arm["artifact"].startswith("copy_K2_from_"):
                source = arm["artifact"].removeprefix("copy_K2_from_")
                coupling = artifacts[unit, source].copy()
                si = ix[source]
                writes[ai, unit], required[ai, unit] = writes[si, unit], required[si, unit]
                asymmetry[ai, unit], symmetric[ai, unit] = (
                    asymmetry[si, unit], symmetric[si, unit])
            else:
                coupling = np.zeros((20, 20))
            result = evaluate(c, unit, arm, coupling, codes, stars, np)
            fidelity[ai, unit], reverse[ai, unit] = result["fidelity"], result["reverse"]
            correct[ai, unit], delivered[ai, unit] = result["correct"], result["delivered"]
            commands[ai, unit], decoded[ai, unit] = result["commands"], result["decoded"]
            if result["completion"]:
                completion[ai, unit] = result["completion"]
            if arm["id"] == "B_CTL_RANDOM":
                random_choices[unit] = result["choices"]

    comparisons, raw_p = [], {}
    for spec in c["comparison_manifest"]:
        difference = fidelity[ix[spec["left"]]]-fidelity[ix[spec["right"]]]
        successes = int((difference > 0).sum())
        p = sign_p(successes)
        gen = rng(c, "ALL", "COMPARISON", "bootstrap", 0, np,
                  comparison=spec["id"])
        samples = difference[gen.integers(0, 10, size=(100000, 10))].mean(axis=1)
        ci = np.quantile(samples, [0.025, 0.975], method="linear")
        item = {**spec, "differences": difference.tolist(),
                "mean_difference": float(difference.mean()),
                "positive_units": successes, "sign_test_p": p,
                "bootstrap_resamples": 100000, "bootstrap_ci95": ci.tolist()}
        comparisons.append(item)
        raw_p[spec["id"]] = p
    decisions = holm(raw_p)
    for item in comparisons:
        item["holm_rejected"] = decisions[item["id"]]
        item["passed"] = bool(item["mean_difference"] >= item["mean_difference_min"]
                              and item["bootstrap_ci95"][0] > 0
                              and item["holm_rejected"])

    mean = lambda arm: float(fidelity[ix[arm]].mean())
    drop = lambda left, right: float((fidelity[ix[left]]-fidelity[ix[right]]).mean())
    gates = {
        "G_PRIMARY_H": mean("B_H_FWD") >= .90 and bool((fidelity[ix["B_H_FWD"]] >= .80).all()),
        "G_PRIMARY_E": mean("B_E_FWD") >= .90 and bool((fidelity[ix["B_E_FWD"]] >= .80).all()),
        "G_REVERSE_H": mean("B_H_REV") >= .90,
        "G_REVERSE_E": mean("B_E_REV") >= .90,
        "G_SCRAMBLE": mean("B_H_SCRAMBLE") <= .55 and drop("B_H_FWD", "B_H_SCRAMBLE") >= .35,
        "G_LIVELIVE_H": drop("B_H_FWD", "B_H_LIVELIVE") >= .50,
        "G_LIVELIVE_E": drop("B_E_FWD", "B_E_LIVELIVE") >= .50,
        "G_SWAP_H": drop("B_H_FWD", "B_H_SWAP") >= .50,
        "G_SWAP_E": drop("B_E_FWD", "B_E_SWAP") >= .50,
        "G_NOLEARN_H": drop("B_H_FWD", "B_CTL_NOLEARN") >= .50,
        "G_NOLEARN_E": drop("B_E_FWD", "B_CTL_NOLEARN") >= .50}

    random_rebuilt = np.empty_like(random_choices)
    scramble_rebuilt = np.empty_like(scramble_choices)
    for unit in range(10):
        for ordinal in range(30):
            random_rebuilt[unit, ordinal] = int(rng(
                c, unit, "ARM", "random_drive_target", ordinal, np,
                "B_CTL_RANDOM").integers(0, 3))
        for ordinal in range(24):
            scramble_rebuilt[unit, ordinal] = int(rng(
                c, unit, "ARM", "scrambled_target", ordinal, np,
                "B_H_SCRAMBLE").integers(0, 2))
    delivery_counts = delivered[ix["B_CTL_RANDOM"]].sum(axis=1)
    finite = bool(np.isfinite(fidelity).all())
    structure_ok = bool((asymmetry <= 1e-12).all() and symmetric.all())
    trained = np.array([a["artifact"] == "train" for a in arms])
    writes_ok = bool(np.array_equal(writes[trained], required[trained]))
    null_ok = bool((delivery_counts >= 29).all()
                   and np.array_equal(random_choices, random_rebuilt)
                   and np.array_equal(scramble_choices, scramble_rebuilt))
    if not finite:
        status = "INVALID-EXECUTION"
    elif not structure_ok:
        status = "INVALID-STRUCTURE"
    elif not writes_ok:
        status = "INVALID-WRITE"
    elif not null_ok:
        status = "INVALID-NULL"
    elif not all(x["passed"] for x in comparisons) or not all(gates.values()):
        status = "NEGATIVE"
    else:
        status = "CONFIRMED-TOY"

    arm_results = [{"id": arm["id"], "unit_fidelities": fidelity[ix[arm["id"]]].tolist(),
                    "mean_fidelity": mean(arm["id"]),
                    "unit_reverse_fidelities": reverse[ix[arm["id"]]].tolist(),
                    "successful_writes": writes[ix[arm["id"]]].tolist(),
                    "required_writes": required[ix[arm["id"]]].tolist()} for arm in arms]
    results = {"schema": "fable-two-slot-results-v1", "status": status,
               "standing_label": c["standing_label"], "claim": c["claim"],
               "ep_inspired_not_certified": True, "arms": arm_results,
               "comparisons": comparisons, "holm_decisions": decisions,
               "non_holm_gates": gates,
               "validity": {"environment": True, "execution": finite,
                            "structure": structure_ok, "write": writes_ok, "null": null_ok}}
    nulls = {"schema": "fable-two-slot-nulls-and-failures-v1",
             "random_assignment_chance": "1/3",
             "scramble_assignment_chance": "1/2 conditional on nonself",
             "random_delivery_counts": delivery_counts.tolist(),
             "random_stream_reconstructed": bool(np.array_equal(random_choices, random_rebuilt)),
             "scramble_stream_reconstructed": bool(np.array_equal(scramble_choices, scramble_rebuilt))}

    (out/"config.json").write_bytes(config_bytes)
    (out/"LABEL.txt").write_text(c["standing_label"]+"\n")
    write_json(out/"command.json", {"schema": "fable-two-slot-command-v1",
               "argv": sys.argv, "cwd": str(Path.cwd()), "one_shot": True,
               "config_sha256": CONFIG_SHA, "environment_sha256": ENV_SHA})
    write_json(out/"environment.json", env)
    write_json(out/"results.json", results)
    write_json(out/"nulls_and_failures.json", nulls)
    np.savez_compressed(out/"raw_arrays.npz", arm_ids=np.array(ids), fidelity=fidelity,
        reverse_fidelity=reverse, correct=correct, delivered=delivered, commanded=commands,
        decoded=decoded, completion_decoded=completion, successful_writes=writes,
        required_writes=required, symmetry_max=asymmetry, symmetry_exact=symmetric,
        random_choices=random_choices, scramble_choices=scramble_choices)
    (out/"summary.md").write_text("# Fable Lane B V3 result\n\nStatus: "+status+
        "\n\n"+c["standing_label"]+
        "\n\nSymmetric association only; EP-inspired, not certified EP.\n")
    return status


def manifest(out: Path, status: str) -> None:
    records = {}
    for name in OUTPUTS:
        if name == "manifest.json":
            continue
        data = (out/name).read_bytes()
        records[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    write_json(out/"manifest.json", {"schema": "fable-two-slot-output-manifest-v1",
        "status": status, "allow_extra": False, "required_paths": list(OUTPUTS),
        "artifacts_excluding_manifest": records})
    actual = sorted(p.name for p in out.iterdir())
    if actual != sorted(OUTPUTS):
        raise RuntimeError("output contract paths violated")
    sizes = [p.stat().st_size for p in out.iterdir()]
    if len(sizes) > 10 or max(sizes) > 536870912 or sum(sizes) > 1073741824:
        raise RuntimeError("output quota violated")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args(argv)
    config_bytes = Path(args.config).read_bytes()
    if hashlib.sha256(config_bytes).hexdigest() != CONFIG_SHA:
        return preflight("immutable_config_digest_mismatch", 2)
    try:
        config = json.loads(config_bytes)
        validate_config(config)
    except Exception:
        return preflight("immutable_config_qualification_failed", 2)

    import numpy as np
    env = environment(np)
    if not env["passed"]:
        return preflight("exact_environment_mismatch", 2)
    try:
        out = output_path(args.out_dir)
    except ValueError as exc:
        return preflight(str(exc), 2)
    out.mkdir(parents=True, exist_ok=False)

    events = out/"events.jsonl"
    event(events, "execution_started", config_sha256=CONFIG_SHA)
    try:
        status = execute(config, config_bytes, out, env, np)
        event(events, "execution_finished", status=status)
        manifest(out, status)
    except Exception as exc:
        event(events, "execution_failed_terminal", error_type=type(exc).__name__,
              message=str(exc)[:512])
        raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
