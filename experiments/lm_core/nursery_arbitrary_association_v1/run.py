"""One frozen finite supervised remapping probe; development evidence only."""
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
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import model as trainer
from experiments.lm_core.nursery_arbitrary_association_v1 import recall as inference

HERE = Path(__file__).resolve().parent
P = json.loads((HERE / "protocol.json").read_text())
ARMS = tuple(P["arms"])
HISTORIES = tuple(P["histories"])
CUES = tuple(range(1, P["prefix"] + 1))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def dump_exclusive(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")


def matrix_receipt(a):
    return {"real": a.real.tolist(), "imag": a.imag.tolist(),
            "sha256": m.association_digest(a), "frobenius_norm": float(np.linalg.norm(a))}


def rng(namespace, seed_text):
    seed = int.from_bytes(hashlib.sha256((namespace + seed_text).encode()).digest()[:8], "big")
    return np.random.Generator(np.random.PCG64(seed))


def initial_bank(seed_text):
    return rng(P["initial_rng_namespace"], seed_text).uniform(
        -np.pi, np.pi, (P["initial_states_per_seed"], m.N))


def random_base(seed_text):
    return np.exp(1j * rng(P["random_map_rng_namespace"], seed_text).uniform(
        -np.pi, np.pi, (m.N_OUTPUT, m.N_SOURCE)))


def norm_match(base, learned):
    norm = float(np.linalg.norm(base))
    require(norm > 0, "zero null base")
    return base * (float(np.linalg.norm(learned)) / norm)


def train(mapping, deadline):
    carrier = m.shared_carrier(P["prefix"])
    carrier_before = carrier.bank.digest()
    a = m.zero_association()
    receipts = []
    rows, active, additive = inference.envelope(1, P["prefix"])
    for clamp in P["training"]["clamp_schedule"]:
        for cue in P["training"]["cue_order"]:
            taught = mapping[cue - 1]
            source = m.harmonic_state(cue)[:m.N_SOURCE].copy()
            teacher = m.harmonic_state(taught)
            cue_vector = np.zeros(m.N)
            cue_vector[:m.N_SOURCE] = source
            initial = np.zeros(m.N)
            transient = m.evolve_association_rk4_batched(
                initial[None, :], rows, active, additive, a[None, ...],
                duration=P["training"]["transient_duration"],
                cue_targets=cue_vector[None, :],
                cue_strengths=np.asarray([P["training"]["source_cue_strength"]]),
                source_masks=np.ones((1, m.N_SOURCE)),
                association_strengths=np.asarray([P["training"]["association_strength"]]),
                output_targets=teacher[None, :],
                output_clamp_strengths=np.asarray([clamp]), deadline=deadline)[0]
            trace = trainer.capture_output_teacher_trace(teacher)
            completed = trainer._source_held_trace_completion(
                transient, carrier, source, trace, deadline=deadline)
            before = m.association_digest(a)
            a = trainer._literal_cnlms_update(a, completed)
            receipts.append({"presentation": len(receipts) + 1, "cue": cue,
                             "taught": taught, "clamp": clamp,
                             "initial_state": initial.tolist(),
                             "transient_state": transient.tolist(),
                             "completed_state": completed.tolist(),
                             "association_before_sha256": before,
                             "association_after": matrix_receipt(a)})
    require(len(receipts) == P["training"]["presentations_per_history"], "training census")
    require(carrier.bank.digest() == carrier_before, "training changed carrier")
    return a, {"mapping": mapping, "initial_association": matrix_receipt(m.zero_association()),
               "presentations": receipts, "final_association": matrix_receipt(a),
               "carrier_sha256": carrier_before}


def specifications(bank, learned, random_matrix):
    """Construct inference inputs WITHOUT reading any taught mapping."""
    initial, sources, matrices, gains, meta = [], [], [], [], []
    nulls = {}
    for history in HISTORIES:
        a = learned[history]
        copy = norm_match(np.eye(m.N_SOURCE, dtype=complex), a)
        random = norm_match(random_matrix, a)
        nulls[history] = {"fixed_copy": matrix_receipt(copy),
                          "random_phase": matrix_receipt(random)}
        for cue in CUES:
            for start in range(len(bank)):
                for arm in ARMS:
                    if arm == "teacher_oracle":
                        continue
                    matrix = (m.zero_association() if arm == "untrained_correct" else
                              copy if arm == "fixed_copy" else
                              random if arm == "random_phase" else a)
                    source = (np.zeros(m.N_SOURCE) if arm == "learned_no_cue" else
                              m.harmonic_state(cue)[:m.N_SOURCE].copy())
                    initial.append(bank[start].copy())
                    sources.append(source)
                    matrices.append(matrix.copy())
                    gains.append(0.0 if arm == "learned_no_cue" else P["cue_strength"])
                    meta.append((history, cue, start, arm))
    return (np.stack(initial), np.stack(sources), np.stack(matrices),
            np.asarray(gains), meta, nulls)


def oracle(bank, deadline):
    """Explicit target-informed teacher feasibility control, never recall."""
    initial, cues, teachers, meta = [], [], [], []
    for history in HISTORIES:
        for cue in CUES:
            for start in range(len(bank)):
                initial.append(bank[start].copy())
                source = np.zeros(m.N)
                source[:m.N_SOURCE] = m.harmonic_state(cue)[:m.N_SOURCE]
                cues.append(source)
                teachers.append(m.harmonic_state(P["histories"][history][cue - 1]))
                meta.append((history, cue, start, "teacher_oracle"))
    initial = np.stack(initial)
    rows, active, additive = inference.envelope(len(initial), P["prefix"])
    pulse = m.evolve_association_rk4_batched(
        initial.copy(), rows, active, additive,
        np.zeros((len(initial), m.N_OUTPUT, m.N_SOURCE), dtype=complex),
        duration=P["pulse_duration"], cue_targets=np.stack(cues),
        cue_strengths=np.full(len(initial), P["cue_strength"]),
        source_masks=np.ones((len(initial), m.N_SOURCE)),
        association_strengths=np.zeros(len(initial)), output_targets=np.stack(teachers),
        output_clamp_strengths=np.full(len(initial), P["oracle_output_clamp_strength"]),
        deadline=deadline)
    release = inference.release(pulse, prefix=P["prefix"], duration=P["release_duration"],
                                dt=P["dt"], deadline=deadline)
    return initial, pulse, release, meta


def score(initial, pulse, release, meta):
    records = []
    for state, cue_end, release_end, (history, cue, start, arm) in zip(
            initial, pulse, release, meta, strict=True):
        requested = P["histories"][history][cue - 1]
        records.append({"history": history, "cue_address": cue, "start": start, "arm": arm,
                        "requested": requested, "initial_sha256": m.digest_float64(state),
                        "cue_state": cue_end.tolist(), "release_state": release_end.tolist(),
                        "cue": m.endpoint_receipt(cue_end, P["prefix"], requested),
                        "release": m.endpoint_receipt(release_end, P["prefix"], requested)})
    return records


def accuracy(rows, endpoint):
    return sum(r[endpoint]["requested_output_correct"] for r in rows) / len(rows)


def turnover(rows):
    pairs = [(r["cue"]["requested_output_correct"], r["release"]["requested_output_correct"])
             for r in rows]
    return {"retained": sum(a and b for a, b in pairs),
            "lost": sum(a and not b for a, b in pairs),
            "gained": sum(not a and b for a, b in pairs),
            "neither": sum(not a and not b for a, b in pairs)}


def summarize(records):
    n = P["initial_states_per_seed"]
    expected = {(h, c, i, a) for h in HISTORIES for c in CUES for i in range(n) for a in ARMS}
    require(len(records) == len(expected), "trial count")
    require({(r["history"], r["cue_address"], r["start"], r["arm"]) for r in records}
            == expected, "trial keys")
    metrics = {}
    for history in HISTORIES:
        metrics[history] = {}
        for arm in ARMS:
            rows = [r for r in records if r["history"] == history and r["arm"] == arm]
            groups = {}
            for cue in CUES:
                rs = [r for r in rows if r["cue_address"] == cue]
                acc = {ep: accuracy(rs, ep) for ep in ("cue", "release")}
                errors = {ep: float(np.median([r[ep]["output_requested_error"] for r in rs]))
                          for ep in ("cue", "release")}
                groups[str(cue)] = {
                    "accuracy": acc, "median_error": errors, "turnover": turnover(rs),
                    "entry": acc["cue"] >= P["accuracy_min"] and errors["cue"] <= P["median_error_max"],
                    "retention": acc["release"] >= P["accuracy_min"]
                    and errors["release"] <= P["median_error_max"]
                    and Fraction(str(acc["cue"])) - Fraction(str(acc["release"]))
                    <= Fraction(str(P["accuracy_drop_max"]))}
            metrics[history][arm] = {
                "cues": groups, "accuracy": {ep: accuracy(rows, ep) for ep in ("cue", "release")},
                "turnover": turnover(rows), "entry": all(g["entry"] for g in groups.values()),
                "retention": all(g["retention"] for g in groups.values())}
    indexed = {(r["history"], r["cue_address"], r["start"]): r for r in records
               if r["arm"] == "learned_correct"}
    pairs = {}
    for cue in CUES:
        pairs[str(cue)] = {}
        for ep in ("cue", "release"):
            hits = 0
            for start in range(n):
                a, b = [indexed[(h, cue, start)] for h in HISTORIES]
                require(a["initial_sha256"] == b["initial_sha256"], "unpaired history")
                require(a["requested"] != b["requested"], "histories do not differ")
                hits += a[ep]["requested_output_correct"] and b[ep]["requested_output_correct"]
            pairs[str(cue)][ep] = hits / n
    return {"histories": metrics, "paired_experience_accuracy": pairs}


def classify(summaries):
    require(len(summaries) == len(P["seed_text"]), "bank census")
    def all_arm(arm, gate):
        return all(s["histories"][h][arm][gate] for s in summaries for h in HISTORIES)
    def advantage(ep):
        return all(Fraction(str(s["histories"][h]["learned_correct"]["accuracy"][ep]))
                   - Fraction(str(s["histories"][h][null]["accuracy"][ep]))
                   >= Fraction(str(P["accuracy_advantage_min"]))
                   for s in summaries for h in HISTORIES for null in P["null_arms"])
    def experience(ep):
        return all(s["paired_experience_accuracy"][str(c)][ep] >= P["paired_history_accuracy_min"]
                   for s in summaries for c in CUES)
    gates = {"oracle_entry": all_arm("teacher_oracle", "entry"),
             "learned_entry": all_arm("learned_correct", "entry"),
             "entry_advantage": advantage("cue"), "entry_experience": experience("cue"),
             "release_absolute_and_drop": all_arm("learned_correct", "retention"),
             "release_advantage": advantage("release"), "release_experience": experience("release")}
    for key, token in zip(tuple(gates)[:4], P["terminal_priority"][:4], strict=True):
        if not gates[key]:
            return token, gates
    if not all(gates[k] for k in tuple(gates)[4:]):
        return P["terminal_priority"][4], gates
    return P["terminal_priority"][5], gates


def source_hashes():
    folders = ["nursery_arbitrary_association_v1", "nursery_multiwell_append_recall_v2",
               "nursery_cue_association_frontier_v1", "nursery_cue_association_frontier_v1_1",
               "nursery_cue_association_frontier_v1_2", "nursery_cue_association_frontier_v1_3",
               "nursery_cue_association_frontier_v1_4"]
    paths = subprocess.check_output(
        ["git", "ls-files", "--", *["experiments/lm_core/" + f for f in folders],
         "experiments/lm_core/run_exact_python.sh"], cwd=ROOT, text=True).splitlines()
    return {p: digest((ROOT / p).read_bytes()) for p in paths}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", action="store_true", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    require(args.output.resolve() == HERE / "artifacts/result.json", "frozen output path")
    require(not subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT),
            "execution requires clean source")
    require(m.DT == P["dt"] and m.N == 14 and m.N_SOURCE == m.N_OUTPUT == 7, "mechanics drift")
    require(list(trainer.v1.TRAIN_TARGET_CLAMP_SCHEDULE) == P["training"]["clamp_schedule"],
            "training schedule drift")
    require(trainer.TRAIN_COMPLETION_DURATION == P["training"]["completion_duration"]
            and trainer.OUTPUT_TEACHER_TRACE_HALF_LIFE == P["training"]["teacher_trace_half_life"]
            and trainer.OUTPUT_TEACHER_TRACE_STRENGTH == P["training"]["teacher_trace_strength"],
            "teacher completion drift")
    args.output.parent.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    deadline = started + P["internal_timeout_seconds"]
    hashes = source_hashes()
    source_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    dump_exclusive(args.output.parent / "attempt.json",
                   {"protocol": P, "source_commit": source_commit, "source_sha256": hashes})
    carrier_digest = m.shared_carrier(P["prefix"]).bank.digest()
    learned, training = {}, {}
    for history in HISTORIES:
        learned[history], training[history] = train(P["histories"][history], deadline)
        dump_exclusive(args.output.parent / ("training_" + history + ".json"), training[history])
        print(json.dumps({"training_complete": history}), flush=True)
    before = {h: m.association_digest(a) for h, a in learned.items()}
    units = []
    for seed_text in P["seed_text"]:
        bank, base = initial_bank(seed_text), random_base(seed_text)
        dump_exclusive(args.output.parent / ("inputs_" + seed_text + ".json"),
                       {"initial_states": bank.tolist(), "random_base": matrix_receipt(base)})
        initial, cues, matrices, gains, meta, nulls = specifications(bank, learned, base)
        pulse, released = inference.recall(
            initial, cues, matrices, gains, prefix=P["prefix"],
            association_gain=P["association_strength"], pulse_duration=P["pulse_duration"],
            release_duration=P["release_duration"], dt=P["dt"], deadline=deadline)
        records = score(initial, pulse, released, meta)
        records += score(*oracle(bank, deadline))
        require({h: m.association_digest(a) for h, a in learned.items()} == before, "inference changed A")
        require(m.shared_carrier(P["prefix"]).bank.digest() == carrier_digest, "carrier drift")
        unit = {"seed_text": seed_text, "initial_states": bank.tolist(),
                "bank_sha256": m.digest_float64(bank), "random_base": matrix_receipt(base),
                "null_matrices": nulls, "records": records, "summary": summarize(records)}
        dump_exclusive(args.output.parent / ("bank_" + seed_text + ".json"), unit)
        units.append(unit)
        print(json.dumps({"bank_complete": seed_text}), flush=True)
    token, gates = classify([u["summary"] for u in units])
    result = {"schema": "nursery-arbitrary-association-development-result-v1",
              "scientific_credit": False, "capability_credit": False,
              "protocol": P, "source_commit": source_commit, "source_sha256": hashes,
              "environment": {"python": platform.python_version(), "numpy": np.__version__},
              "carrier_sha256": carrier_digest, "training": training,
              "units": units, "terminal": token, "gates": gates,
              "wall_seconds": time.monotonic() - started}
    dump_exclusive(args.output, result)
    print(json.dumps({"terminal": token, "result_sha256": digest(args.output.read_bytes())}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

