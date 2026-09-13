"""One frozen substrate-only development census; never the SH06 evaluation."""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import time

from . import mechanism as M

DOMAIN = "SH06_RR01|development-v1"
CENTERS = (32768, 98304)
OFFSETS = (-1024, 1024, -2048, 2048)
WORLDS = ((False, False), (False, True), (True, False), (True, True))


def tape(world, replicate, purpose, ordinal, size):
    address = f"{DOMAIN}|{world}|{replicate}|{purpose}|{ordinal}"
    data = bytearray(hashlib.shake_256(address.encode("ascii")).digest(size))
    for pos in range(0, size, 3):
        data[pos] &= 1
    raw = bytes(data)
    return raw, {"address": address, "bytes": size,
                 "sha256": hashlib.sha256(raw).hexdigest()}


def score_rows(rows):
    if not rows:
        raise ValueError("empty denominator")
    correct = sum(r["action"] is not None and r["action"] == r["truth"] for r in rows)
    return {"correct": correct, "total": len(rows), "accuracy": correct / len(rows),
            "abstentions": sum(r["action"] is None for r in rows)}


def summarize(routing, trajectories):
    expected_routing = {(w, r, a, b, p) for w in range(4) for r in range(8)
                        for a in M.ARMS for b in (4, 13) for p in range(8)}
    expected_paths = {(w, r, a, b, s, t) for w in range(4) for r in range(8)
                      for a in M.ARMS for b in (4, 13) for s in range(2) for t in range(8)}
    route_keys = [(r["world"], r["replicate"], r["arm"], r["boundary"], r["point"]) for r in routing]
    path_keys = [(r["world"], r["replicate"], r["arm"], r["boundary"], r["start"], r["step"]) for r in trajectories]
    if (len(route_keys) != len(expected_routing) or set(route_keys) != expected_routing or
            len(path_keys) != len(expected_paths) or set(path_keys) != expected_paths):
        raise ValueError("wrong, duplicate or incomplete row identity census")
    result = {}
    for arm in M.ARMS:
        result[arm] = {}
        for boundary in (4, 13):
            rows = [r for r in routing if r["arm"] == arm and r["boundary"] == boundary]
            paths = [r for r in trajectories if r["arm"] == arm and r["boundary"] == boundary]
            if len(rows) != 256 or len(paths) != 512:
                raise ValueError("incomplete arm/boundary denominator")
            groups = {}
            for row in paths:
                groups.setdefault((row["world"], row["replicate"], row["start"]), []).append(row)
            if len(groups) != 64 or any(len(p) != 8 for p in groups.values()):
                raise ValueError("incomplete trajectory")
            complete = sum(all(r["action"] is not None and r["action"] == r["truth"]
                               for r in p) for p in groups.values())
            result[arm][str(boundary)] = {
                "routing": score_rows(rows), "trajectory_hops": score_rows(paths),
                "complete_trajectories": {"correct": complete, "total": 64,
                                          "accuracy": complete / 64}}
    return result


def run():
    started = time.monotonic()
    routing, trajectories, events, inputs, snapshots, accounting = [], [], [], [], [], []
    for world, truth in enumerate(WORLDS):
        for replicate in range(8):
            prefix = {"world": world, "replicate": replicate}
            def words(purpose, ordinal, size):
                raw, binding = tape(world, replicate, purpose, ordinal, size)
                inputs.append(binding)
                return raw
            training = [words("training", i, M.R.TRAIN_BYTES) for i in range(11)]
            heldout = [words("heldout", i, M.TAPE_BYTES) for i in range(8)]
            detection = words("detection", 0, M.TAPE_BYTES)
            path_words = [words("trajectory", i, M.TAPE_BYTES) for i in range(16)]
            surrogate_address = f"{DOMAIN}|{world}|{replicate}|scramble|0"
            surrogate_byte = hashlib.shake_256(surrogate_address.encode("ascii")).digest(1)[0]
            surrogate = (bool(surrogate_byte & 1), bool(surrogate_byte & 2))
            inputs.append({"address": surrogate_address, "bytes": 1,
                           "sha256": hashlib.sha256(bytes([surrogate_byte])).hexdigest()})
            learners = {arm: M.Learner(arm) for arm in M.ARMS}
            retired = {}

            def record(arm, kind, **extra):
                events.append({**prefix, "arm": arm, "kind": kind,
                               "snapshot": learners[arm].snapshot(), **extra})

            def label(arm, cell, changed):
                values = surrogate if arm == "scramble" else truth
                return not values[0] if changed and cell == 0 and arm != "unchanged_world_twin" else values[cell]

            for ordinal, cell in enumerate((0, 0, 1)):
                for arm, learner in learners.items():
                    observed = label(arm, cell, False)
                    learner.acquire(CENTERS[cell], observed, training[ordinal])
                    record(arm, "acquire", cell=cell, observed=observed,
                           tape_sha256=hashlib.sha256(training[ordinal]).hexdigest())
                if ordinal == 1:
                    for arm, learner in list(learners.items()):
                        before = learner.snapshot()
                        retired[arm] = before
                        checkpoint = learner.checkpoint()
                        learners[arm] = M.Learner(arm, checkpoint)
                        if learners[arm].state.memory != tuple(before["memory"]):
                            raise ValueError("current checkpoint changed memory")
                        events.append({**prefix, "arm": arm, "kind": "restart",
                                       "before": before, "checkpoint": checkpoint.hex(),
                                       "snapshot": learners[arm].snapshot()})

            def evaluate(boundary):
                for arm, learner in learners.items():
                    memory_before = learner.state
                    for point, data in enumerate(heldout):
                        cell, offset = divmod(point, 4)
                        sample = CENTERS[cell] + OFFSETS[offset]
                        result = learner.read(sample, data)
                        routing.append({**prefix, "arm": arm, "boundary": boundary,
                            "point": point, "cell": cell, "sample": sample,
                            "truth": label("unchanged_world_twin" if arm == "unchanged_world_twin" else "treatment", cell, boundary == 13),
                            "action": result.decision, "readout": asdict(result),
                            "tape_sha256": hashlib.sha256(data).hexdigest()})
                    for start in (0, 1):
                        cell = start
                        for step in range(8):
                            data = path_words[8 * start + step]
                            sample = None if cell is None else CENTERS[cell] + OFFSETS[step % 4]
                            result = None if cell is None else learner.read(sample, data)
                            observed_truth = None if cell is None else label(
                                "unchanged_world_twin" if arm == "unchanged_world_twin" else "treatment", cell, boundary == 13)
                            action = None if result is None else result.decision
                            trajectories.append({**prefix, "arm": arm, "boundary": boundary,
                                "start": start, "step": step, "cell": cell, "sample": sample,
                                "truth": observed_truth, "action": action,
                                "readout": None if result is None else asdict(result),
                                "tape_sha256": hashlib.sha256(data).hexdigest()})
                            cell = None if action is None else int(action)
                    if learner.state != memory_before or learner.pending is not None:
                        raise ValueError("evaluation changed learned/control state")
                    snapshots.append({**prefix, "arm": arm, "boundary": boundary,
                                      "snapshot": learner.snapshot(),
                        "diagnostic_only_margins": [
                            {"cell": cell, "true_bit_mean_numerator":
                             63 * (65536 - M.R.cutoff(-learner.state.memory[cell])),
                             "denominator": 64 * 65536,
                             "truth": label("unchanged_world_twin" if arm == "unchanged_world_twin" else "treatment", cell, boundary == 13)}
                            for cell in (0, 1)]})

            evaluate(4)
            protected = {arm: learner.state.memory[1] for arm, learner in learners.items()}
            for arm, learner in learners.items():
                own = learner.query(CENTERS[0], detection)
                record(arm, "query", readout=asdict(own))
                observed = label(arm, 0, True)
                learner.observe(observed)
                record(arm, "observe", observed=observed)
            for ordinal in range(3, 11):
                for arm, learner in learners.items():
                    learner.advance(training[ordinal])
                    if learner.state.memory[1] != protected[arm]:
                        raise ValueError("revision changed protected memory")
                    record(arm, "advance", ordinal=ordinal)
            evaluate(13)
            for arm, learner in learners.items():
                learner.close()
                record(arm, "close")
                final = learner.snapshot()
                costs = {key: retired[arm][key] + final[key] for key in
                         ("observations", "proposals", "admitted", "changes", "endpoint_samples", "saturations")}
                costs["training_endpoint_samples"] = costs["proposals"] * 2 * M.R.TRIALS
                accounting.append({**prefix, "arm": arm, **costs,
                    "permission": learner.permission,
                    "missed_change": arm != "unchanged_world_twin" and not learner.permission,
                    "false_permission": arm == "unchanged_world_twin" and learner.permission,
                    "restart_kind": "new Python object from exactly five current-memory bytes",
                    "protected_memory_exact": True})
            print(f"RR01 development lineage {world * 8 + replicate + 1}/32", flush=True)
    if len(routing) != 5632 or len(trajectories) != 11264:
        raise ValueError("incomplete full census")
    summaries = summarize(routing, trajectories)
    treatment = summaries["treatment"]
    targets = {
        "acquisition_routing_99pct": treatment["4"]["routing"]["correct"] * 100 >= 99 * 256,
        "revision_routing_99pct": treatment["13"]["routing"]["correct"] * 100 >= 99 * 256,
        "final_trajectory_90pct": treatment["13"]["complete_trajectories"]["correct"] * 10 >= 9 * 64,
    }
    return {"schema": "rr01-development-v1", "credit": False, "domain": DOMAIN,
            "status": "development_targets_met" if all(targets.values()) else "development_targets_not_met",
            "scope": "post-SH06 development, not held-out scientific evidence or oscillator advantage",
            "parameters": {"endpoints": M.SAMPLES, "center": "63/128", "half_width": "1/128"},
            "targets": targets, "summaries": summaries, "routing": routing,
            "trajectories": trajectories, "events": events, "inputs": inputs,
            "snapshots": snapshots, "accounting": accounting, "seconds": time.monotonic() - started,
            "trust": "deterministic SHAKE inputs are not an independent-word probability theorem"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    # One exclusive output claim before any development tape is generated.
    with output.open("x", encoding="utf-8") as stream:
        result = run()
        json.dump(result, stream, sort_keys=True, separators=(",", ":"))
        stream.write("\n")
    print(json.dumps({key: result[key] for key in ("status", "targets", "summaries", "seconds")}, sort_keys=True))


if __name__ == "__main__":
    main()
