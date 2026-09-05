"""Frozen target-independent initialization probe; development evidence only."""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from experiments.lm_core.nursery_cue_association_frontier_v1_4 import model as m

HERE = Path(__file__).resolve().parent
PROTOCOL = json.loads((HERE / "protocol.json").read_text())
ARMS = tuple(PROTOCOL["arms"])
TARGETS = tuple(range(1, PROTOCOL["prefix"] + 1))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def initial_bank(seed_text):
    """No target, cue, arm, outcome, or rejection enters this generator."""
    seed = int.from_bytes(hashlib.sha256(
        ("target-neutral-cue-development-v1/" + seed_text).encode()
    ).digest()[:8], "big")
    return np.random.Generator(np.random.PCG64(seed)).uniform(
        -np.pi, np.pi, (PROTOCOL["initial_states_per_seed"], m.N)
    )


def arm_spec(arm, target, association):
    shared = m.shared_carrier(PROTOCOL["prefix"])
    cue = np.zeros(m.N, dtype=np.float64)
    cue_address = target % len(TARGETS) + 1 if arm == "learned_wrong" else target
    if arm != "learned_no_cue":
        # Output coordinates are never supplied as an inference teacher.
        cue[:m.N_SOURCE] = m.harmonic_state(cue_address)[:m.N_SOURCE]
    return (
        m.target_oracle_carrier(target) if arm == "target_specific_oracle" else shared,
        m.zero_association() if arm in ("untrained_correct", "target_specific_oracle") else association,
        cue,
        0.0 if arm == "learned_no_cue" else PROTOCOL["cue_strength"],
        0.0 if arm == "target_specific_oracle" else PROTOCOL["association_strength"],
    )


def batch_specs(bank, association):
    initial, specs, meta = [], [], []
    for target in TARGETS:
        for start in range(len(bank)):
            for arm in ARMS:
                initial.append(bank[start].copy())
                specs.append(arm_spec(arm, target, association))
                meta.append((target, start, arm))
    return np.stack(initial), specs, meta


def envelope(carriers):
    packed = [m.padded_carrier(c) for c in carriers]
    return (np.stack([p[0] for p in packed]),
            np.stack([p[1] for p in packed]),
            np.asarray([p[2] for p in packed], dtype=bool))


def evolve(bank, association, deadline):
    initial, specs, meta = batch_specs(bank, association)
    rows, active, additive = envelope([s[0] for s in specs])
    cue_end = m.evolve_association_rk4_batched(
        initial.copy(), rows, active, additive,
        np.stack([s[1] for s in specs]),
        duration=PROTOCOL["pulse_duration"],
        cue_targets=np.stack([s[2] for s in specs]),
        cue_strengths=np.asarray([s[3] for s in specs]),
        source_masks=np.ones((len(specs), m.N_SOURCE)),
        association_strengths=np.asarray([s[4] for s in specs]),
        deadline=deadline,
    )
    # Literal pulse endpoints; carrier only. No source cue, A-drive or teacher.
    release_rows, release_active, release_additive = envelope(
        [m.shared_carrier(PROTOCOL["prefix"])] * len(specs)
    )
    release_end = m.v2.evolve_rk4_batched_carriers(
        cue_end.copy(), release_rows, release_active, release_additive,
        duration=PROTOCOL["release_duration"], dt=PROTOCOL["dt"], deadline=deadline,
    )
    records = []
    for index, (target, start, arm) in enumerate(meta):
        records.append({
            "target": target, "start": start, "arm": arm,
            "initial_sha256": m.digest_float64(initial[index]),
            "cue_state": cue_end[index].tolist(),
            "release_state": release_end[index].tolist(),
            "cue": m.endpoint_receipt(cue_end[index], len(TARGETS), target),
            "release": m.endpoint_receipt(release_end[index], len(TARGETS), target),
        })
    return records


def accuracy(records, endpoint):
    return sum(r[endpoint]["requested_output_correct"] for r in records) / len(records)


def summarize(records):
    require(len(records) == len(TARGETS) * PROTOCOL["initial_states_per_seed"] * len(ARMS),
            "trial census mismatch")
    require(len({(r["target"], r["start"], r["arm"]) for r in records}) == len(records),
            "duplicate trial")
    metrics = {}
    for arm in ARMS:
        rows = [r for r in records if r["arm"] == arm]
        require(len(rows) == len(TARGETS) * PROTOCOL["initial_states_per_seed"], "arm census")
        targets = {}
        for target in TARGETS:
            rs = [r for r in rows if r["target"] == target]
            require(len(rs) == PROTOCOL["initial_states_per_seed"], "target census")
            a = {ep: accuracy(rs, ep) for ep in ("cue", "release")}
            e = {ep: float(np.median([r[ep]["output_requested_error"] for r in rs]))
                 for ep in ("cue", "release")}
            entry = a["cue"] >= PROTOCOL["accuracy_min"] and e["cue"] <= PROTOCOL["median_error_max"]
            retention = (a["release"] >= PROTOCOL["accuracy_min"]
                         and e["release"] <= PROTOCOL["median_error_max"]
                         and a["cue"] - a["release"] <= PROTOCOL["accuracy_drop_max"])
            targets[str(target)] = {"accuracy": a, "median_error": e,
                                    "entry": entry, "retention": retention}
        metrics[arm] = {
            "targets": targets,
            "accuracy": {ep: accuracy(rows, ep) for ep in ("cue", "release")},
            "entry": all(t["entry"] for t in targets.values()),
            "retention": all(t["retention"] for t in targets.values()),
        }
    return metrics


def classify(summaries):
    require(len(summaries) == len(PROTOCOL["seed_text"]), "seed census mismatch")
    oracle = all(s["target_specific_oracle"]["entry"] and
                 s["target_specific_oracle"]["retention"] for s in summaries)
    wrong = all(s["learned_wrong"]["accuracy"]["release"] <=
                PROTOCOL["wrong_requested_accuracy_max"] for s in summaries)
    entry = all(s["learned_correct"]["entry"] for s in summaries)
    retention = all(s["learned_correct"]["retention"] for s in summaries)
    advantage = all(
        Fraction(str(s["learned_correct"]["accuracy"][ep])) -
        Fraction(str(s[control]["accuracy"][ep])) >=
        Fraction(str(PROTOCOL["accuracy_advantage_min"]))
        for s in summaries for ep in ("cue", "release")
        for control in ("learned_no_cue", "untrained_correct")
    )
    gates = {"oracle": oracle, "wrong_cue": wrong, "entry": entry,
             "retention": retention, "accuracy_advantage": advantage}
    for gate, token in zip(gates.values(), PROTOCOL["terminal_priority"][:-1], strict=True):
        if not gate:
            return token, gates
    return PROTOCOL["terminal_priority"][-1], gates


def source_hashes():
    folders = ["nursery_target_neutral_cue_v1", "nursery_multiwell_append_recall_v2",
               "nursery_cue_association_frontier_v1", "nursery_cue_association_frontier_v1_1",
               "nursery_cue_association_frontier_v1_2", "nursery_cue_association_frontier_v1_3",
               "nursery_cue_association_frontier_v1_4"]
    paths = subprocess.check_output(
        ["git", "ls-files", "--", *["experiments/lm_core/" + f for f in folders],
         "experiments/lm_core/run_exact_python.sh"], cwd=ROOT, text=True
    ).splitlines()
    return {p: digest((ROOT / p).read_bytes()) for p in paths}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", action="store_true", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    expected = HERE / "artifacts" / "result.json"
    require(args.output.resolve() == expected, "output differs from frozen path")
    require(not subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT),
            "execution requires clean source")
    require(PROTOCOL["dt"] == m.DT and m.N == 14 and m.N_SOURCE == 7, "inherited mechanics drift")
    # Refuse reuse before training or RNG. A partial attempt is never overwritten.
    args.output.parent.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    deadline = started + PROTOCOL["internal_timeout_seconds"]
    source_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    hashes = source_hashes()
    carrier_digest = m.shared_carrier(PROTOCOL["prefix"]).bank.digest()
    association, training = m.train_association(PROTOCOL["prefix"], deadline=deadline)
    association_before = m.association_digest(association)
    units = []
    for seed_text in PROTOCOL["seed_text"]:
        bank = initial_bank(seed_text)
        records = evolve(bank, association, deadline)
        require(m.association_digest(association) == association_before, "inference changed A")
        require(m.shared_carrier(PROTOCOL["prefix"]).bank.digest() == carrier_digest, "carrier drift")
        summary = summarize(records)
        units.append({"seed_text": seed_text, "initial_states": bank.tolist(),
                      "bank_sha256": m.digest_float64(bank), "records": records, "summary": summary})
        print(json.dumps({"unit_complete": len(units), "seed_text": seed_text}), flush=True)
    token, gates = classify([u["summary"] for u in units])
    result = {
        "schema": "nursery-target-neutral-cue-development-result-v1",
        "scientific_credit": False, "capability_credit": False,
        "protocol": PROTOCOL, "source_commit": source_commit, "source_sha256": hashes,
        "environment": {"python": platform.python_version(), "numpy": np.__version__},
        "carrier_sha256": carrier_digest, "association_sha256": association_before,
        "association_real": association.real.tolist(), "association_imag": association.imag.tolist(),
        "training": training, "units": units, "terminal": token, "gates": gates,
        "wall_seconds": time.monotonic() - started,
    }
    with args.output.open("x") as stream:
        json.dump(result, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")
    print(json.dumps({"terminal": token, "result_sha256": digest(args.output.read_bytes())}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
