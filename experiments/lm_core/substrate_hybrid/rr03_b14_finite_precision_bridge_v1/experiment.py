"""B14 known-benchmark numerical refinement driver. Evaluator truth never enters a learner read/write.

Source qualification may import this file and inspect the schedule, but must
not call events/geometry/main on evaluation lineages before toy authorization.
"""
from hashlib import sha256
import json
from pathlib import Path
import signal
import subprocess
import sys
import time

from . import learner as L, controls as C
from ..rr03_b13_projected_learner_v1 import experiment as B13
from fractions import Fraction as F

OUT = Path("experiments/lm_core/substrate_hybrid/rr03_b14_finite_precision_bridge_v1/artifacts/competence_v1")
EVAL = L.DOMAINS[1]
CHILD = ("import sys;from pathlib import Path;sys.path.insert(0,str(Path.cwd()));"
         "from experiments.lm_core.substrate_hybrid.rr03_b14_finite_precision_bridge_v1.controls import main;main()")


events = B13.events
requests = B13.requests


class Writer:
    def __init__(self, root):
        root.mkdir(parents=True, exist_ok=False)
        self.root, self.count = root, 0
        self.file = (root / "rows.jsonl").open("xb")

    def emit(self, row):
        raw = L.canonical(row) + b"\n"
        if self.count + len(raw) > 126 * 1024**2:
            raise RuntimeError("rows artifact ceiling")
        self.file.write(raw); self.file.flush()
        self.count += len(raw)

    def finish(self, summary):
        self.file.close()
        raw = L.canonical(summary) + b"\n"
        if len(raw) > 1024**2:
            raise RuntimeError("summary ceiling")
        with (self.root / "summary.json").open("xb") as f:
            f.write(raw)
        inventory = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes()).hexdigest()}
                     for p in sorted(self.root.iterdir()) if p.is_file()}
        raw = L.canonical(inventory) + b"\n"
        if len(raw) > 1024**2:
            raise RuntimeError("inventory ceiling")
        with (self.root / "manifest.json").open("xb") as f:
            f.write(raw)


def add_cost(totals, detail):
    for field, value in detail.get("cost", {}).items():
        if type(value) is not int or value < 0:
            raise ValueError("cost type")
        if field in ("workspace_slots_upper_bound", "operation_limit"):
            totals[field] = max(totals.get(field, 0), value)
        else:
            totals[field] = totals.get(field, 0) + value
    if "tapes" in detail:
        audit = detail["tapes"]
        totals["generated_tape_bytes"] = totals.get("generated_tape_bytes", 0) + audit["bytes"]
        totals["generated_tapes"] = totals.get("generated_tapes", 0) + audit["tapes"]


def read(memory, key, at, innovation=None):
    return memory.read(key, at)


def geometry(domain, lineage):
    return B13.geometry(domain, lineage)


def fresh_check(memory, lineage, arm, tick, history, budget, pc, writer):
    checkpoint = memory.checkpoint()
    req = [[key, None] for key in range(8)] + [[key, t] for t, key, _ in reversed(history[-4:])]
    payload = L.canonical({"checkpoint_hex": checkpoint.hex(), "requests": req})
    writer.emit({"kind": "fresh_restore_started", "lineage": lineage, "arm": arm, "tick": tick,
                 "checkpoint_hex": checkpoint.hex(), "requests": req,
                 "partial_consumption_known": False})
    expected = C.read_batch(checkpoint, req)
    # Existing owned-group supervisor: bounded streams, time, RSS, quiescence.
    stdout = pc.run_bounded([sys.executable, "-I", "-B", "-c", CHILD], budget, payload)
    actual = json.loads(stdout, object_pairs_hook=L.unique)
    if actual != expected or bytes.fromhex(actual["checkpoint_hex"]) != checkpoint:
        raise RuntimeError("fresh-process checkpoint/read mismatch")
    return {"kind": "fresh_restore", "lineage": lineage, "arm": arm, "tick": tick,
            "requests": req, "checkpoint_sha256": sha256(checkpoint).hexdigest(),
            "result": actual, "passed": True,
            "transport_input_bytes": len(payload), "transport_output_bytes": len(stdout),
            "scope": "same current checkpoint; no observation replay; outside performance denominator"}


def new_totals():
    return {"observations": 0, "current_admissions": 0, "history_admissions": 0,
        "current_acquisitions_correct": 0, "current_revisions_correct": 0,
        "unchanged_correct_held": 0, "unchanged_correct_lost": 0,
        "unchanged_incorrect_gained": 0, "unchanged_incorrect_held": 0,
        "cohorts": {k: {"queries": 0, "correct": 0} for k in (
            "known_current", "unknown_current", "window_history", "expired_history")},
        "costs": {}, "observation_costs": {}, "query_costs": {}, "max_observation_operations": 0,
        "diagnostic_costs": {}, "fresh_restore_costs": {}, "fresh_restores": 0,
        "max_checkpoint_bytes": 0, "refusals": {}, "per_lineage": {}}


def main():
    from ..rr01_runtime_repair_v1 import process_control as pc
    branch = subprocess.check_output(["git", "branch", "--show-current"], text=True).strip()
    if not branch.startswith("codex/run-") or subprocess.check_output(["git", "status", "--porcelain"]):
        raise RuntimeError("requires clean registered run worktree")
    old_limits = pc.FREE_BYTES, pc.RSS_BYTES
    pc.FREE_BYTES, pc.RSS_BYTES = 5 * 1024**3, 2 * 1024**3
    budget = pc.Budget(seconds=1680)
    budget.check()
    writer = Writer(OUT)
    totals = {arm: new_totals() for arm in C.ARMS}
    errors, failures, geo = [], [], []
    counts = {"observations": 0, "queries": 0, "fresh_restores": 0}
    current_id, memory, stream = None, None, None
    references = {}
    refinement_costs = {"fraction_constructions": 0, "subtractions": 0, "absolute_values": 0,
                        "comparisons": 0, "retained_reference_scalar_peak": 0}
    retained_reference_scalars = 0

    def interrupted(signum, _):
        raise InterruptedError(f"signal {signum}; no retry")

    previous = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    try:
        for lineage in range(4):
            references = {}
            retained_reference_scalars = 0
            g = geometry(EVAL, lineage); geo.append(g["gate"]); writer.emit(g)
            schedule = events(EVAL, lineage)
            writer.emit({"kind": "schedule", "lineage": lineage, "events": schedule})
            for arm in C.ARMS:
                memory = C.make(arm, EVAL, lineage)
                history, truth = [], {}
                total = totals[arm]
                local = {"observations": 0, "known_current_queries": 0, "known_current_correct": 0,
                         "window_history_queries": 0, "window_history_correct": 0}
                total["per_lineage"][str(lineage)] = local
                for tick, key, value in schedule:
                    budget.phase = f"lineage{lineage}:{arm}:tick{tick}"
                    budget.check()
                    unchanged_before = {}
                    for old_key, old_value in sorted(truth.items()):
                        if old_key == key:
                            continue
                        current_id = f"{lineage}:{arm}:{tick}:diagnostic:{old_key}"
                        stream = None
                        writer.emit({"kind": "started", "id": current_id, "checkpoint_sha256": sha256(memory.checkpoint()).hexdigest()})
                        actual, detail = read(memory, old_key, None, stream)
                        unchanged_before[old_key] = actual == old_value
                        add_cost(total["diagnostic_costs"], detail)
                        writer.emit({"kind": "diagnostic", "id": current_id, "key": old_key,
                                     "expected": old_value, "actual": actual, "detail": detail})
                    was_revision = key in truth
                    before = memory.checkpoint()
                    current_id = f"{lineage}:{arm}:{tick}:observe"
                    stream = None
                    writer.emit({"kind": "started", "id": current_id, "checkpoint_hex": before.hex()})
                    result = (memory.observe(key, value, tick, innovation=stream) if isinstance(memory, C.Control)
                              else memory.observe(key, value, tick))
                    if arm == "reset" and tick == 16:
                        result["pre_reset_checkpoint_hex"] = memory.checkpoint().hex()
                        memory.reset()
                        result["intentional_reset_after_observe"] = True
                    history.append((tick, key, value)); truth[key] = value
                    after = memory.checkpoint()
                    if arm == "exact":
                        references[(lineage, tick)] = (memory.current, memory.history)
                        retained_reference_scalars += 96
                    elif arm == "projected":
                        reference = references[(lineage, tick)]
                        differences = [abs(F(x, L.S)-y)
                            for bank, exact in zip((memory.current, memory.history), reference, strict=True)
                            for row, exactrow in zip(bank, exact, strict=True)
                            for x, y in zip(row, exactrow, strict=True)]
                        maximum = max(differences)
                        cost = {"fraction_constructions": 96, "subtractions": 96,
                                "absolute_values": 96, "comparisons": 95}
                        for field, value_count in cost.items(): refinement_costs[field] += value_count
                        writer.emit({"kind": "refinement_state", "lineage": lineage, "tick": tick,
                            "max_coordinate_error": [maximum.numerator, maximum.denominator], "cost": cost,
                            "scope": "evaluator only; reference never passed to treatment"})
                    total["max_checkpoint_bytes"] = max(total["max_checkpoint_bytes"], len(before), len(after))
                    writer.emit({"kind": "observation", "id": current_id, "lineage": lineage, "arm": arm,
                        "tick": tick, "key": key, "value": value, "actual_revision": was_revision,
                        "result": result, "checkpoint_hex": after.hex()})
                    total["observations"] += 1; local["observations"] += 1; counts["observations"] += 1
                    add_cost(total["costs"], result)
                    add_cost(total["observation_costs"], result)
                    total["max_observation_operations"] = max(total["max_observation_operations"],
                        result["cost"].get("integer_operations", result["cost"].get("rational_operations", 0)))
                    for name in ("current", "history"):
                        total[name + "_admissions"] += int(result[name]["admitted"])
                        if "refusal" in result[name]:
                            reason = name + ":" + result[name]["refusal"]
                            total["refusals"][reason] = total["refusals"].get(reason, 0) + 1
                    after_current = {}
                    for index, request in enumerate(requests(history)):
                        current_id = f"{lineage}:{arm}:{tick}:query:{index}"
                        stream = None
                        writer.emit({"kind": "started", "id": current_id, "checkpoint_sha256": sha256(after).hexdigest()})
                        actual, detail = read(memory, request["key"], request["at"], stream)
                        if memory.checkpoint() != after:
                            raise RuntimeError("query mutated persistent state")
                        correct = actual == request["expected"]
                        if request["at"] is None:
                            after_current[request["key"]] = correct
                        cohort = request["cohort"]
                        total["cohorts"][cohort]["queries"] += 1
                        total["cohorts"][cohort]["correct"] += int(correct)
                        if cohort in ("known_current", "window_history"):
                            local[cohort + "_queries"] += 1
                            local[cohort + "_correct"] += int(correct)
                        add_cost(total["costs"], detail)
                        add_cost(total["query_costs"], detail)
                        writer.emit({"kind": "query", "id": current_id, "lineage": lineage, "arm": arm,
                                     "tick": tick, **request, "actual": actual, "correct": correct, "detail": detail})
                        if arm == "exact":
                            references[(lineage, tick, index)] = detail.get("scores", [])
                            retained_reference_scalars += len(detail.get("scores", []))
                        elif arm == "projected":
                            exact_scores = references[(lineage, tick, index)]
                            measured_scores = detail.get("scores", [])
                            errors_pair = [abs(F(*x)-F(*y)) for x, y in zip(measured_scores, exact_scores, strict=True)] if len(measured_scores) == len(exact_scores) else []
                            cost = {"fraction_constructions": 2*len(errors_pair), "subtractions": len(errors_pair),
                                    "absolute_values": len(errors_pair), "comparisons": 0}
                            for field, value_count in cost.items(): refinement_costs[field] += value_count
                            writer.emit({"kind": "refinement_scores", "lineage": lineage, "tick": tick, "index": index,
                                "fixed_scores": measured_scores, "exact_scores": exact_scores,
                                "absolute_errors": [[e.numerator, e.denominator] for e in errors_pair], "cost": cost})
                        refinement_costs["retained_reference_scalar_peak"] = max(
                            refinement_costs["retained_reference_scalar_peak"], retained_reference_scalars)
                        counts["queries"] += 1
                    field = "current_revisions_correct" if was_revision else "current_acquisitions_correct"
                    total[field] += int(after_current[key])
                    transitions = []
                    for old_key, old_correct in unchanged_before.items():
                        new_correct = after_current[old_key]
                        label = ("correct_held" if new_correct else "correct_lost") if old_correct else (
                            "incorrect_gained" if new_correct else "incorrect_held")
                        total["unchanged_" + label] += 1
                        transitions.append({"key": old_key, "transition": label})
                    writer.emit({"kind": "competence", "lineage": lineage, "arm": arm, "tick": tick,
                                 "unchanged": transitions, "target_correct": after_current[key]})
                    if tick in (16, 32):
                        current_id = f"{lineage}:{arm}:{tick}:fresh_restore"
                        stream = None  # Never attribute a preceding query's tape to a restore failure.
                        row = fresh_check(memory, lineage, arm, tick, history, budget, pc, writer)
                        writer.emit(row)
                        for _ in range(2):
                            add_cost(total["fresh_restore_costs"], {"cost": row["result"]["restore_codec_cost"]})
                        for detail in row["result"]["details"]:
                            # Both parent and child perform the same reads.
                            add_cost(total["fresh_restore_costs"], detail)
                            add_cost(total["fresh_restore_costs"], detail)
                        if "tapes" in row["result"]:
                            for _ in range(2):
                                add_cost(total["fresh_restore_costs"], {"tapes": row["result"]["tapes"]})
                        total["fresh_restores"] += 1; counts["fresh_restores"] += 1
                    print(json.dumps({"lineage": lineage, "arm": arm, "tick": tick,
                                      "observations_complete": counts["observations"]}), flush=True)
        if counts != {"observations": 896, "queries": 13552, "fresh_restores": 56}:
            raise RuntimeError("full census mismatch")
        expected_cohorts = {"known_current": 912, "unknown_current": 112, "window_history": 488, "expired_history": 424}
        for total in totals.values():
            if {k: row["queries"] for k, row in total["cohorts"].items()} != expected_cohorts:
                raise RuntimeError("cohort census mismatch")
        # Frozen planted boundary corpus is separate from the competence census.
        from .test_source import hostile_census
        writer.emit({"kind": "hostility", "results": hostile_census()})
        budget.check()
    except BaseException as error:
        errors.append((type(error).__name__ + ": " + str(error))[:4096])
        failure = {"kind": "failure", "id": current_id, "error": errors[-1],
                   "partial_consumption_known": False, "unmeasured_consumption": None,
                   "partial_observation": getattr(error, "partial_observation", None)}
        try:
            failure["checkpoint_hex_available"] = memory.checkpoint().hex() if memory is not None else None
            failure["tapes"] = stream.audit() if stream is not None else None
            writer.emit(failure)
        except BaseException as secondary:
            failure["recording_error"] = repr(secondary)[:4096]
            print(json.dumps(failure), file=sys.stderr, flush=True)
        failures.append(failure)
        raise
    finally:
        projected = totals["projected"]
        known = lambda arm: totals[arm]["cohorts"]["known_current"]["correct"]
        competence = (not errors and counts["observations"] == 896 and all(geo) and
            projected["current_admissions"] == projected["history_admissions"] == 128 and
            known("projected") == 912 and projected["cohorts"]["window_history"]["correct"] == 488 and
            projected["current_acquisitions_correct"] == 32 and projected["current_revisions_correct"] == 96 and
            projected["unchanged_correct_lost"] == 0 and projected["fresh_restores"] == 8 and
            known("exact") == 912 and totals["exact"]["cohorts"]["window_history"]["correct"] == 488 and
            totals["exact"]["unchanged_correct_lost"] == 0 and totals["exact"]["fresh_restores"] == 8 and
            totals["exact"]["current_acquisitions_correct"] == 32 and totals["exact"]["current_revisions_correct"] == 96 and
            totals["exact"]["current_admissions"] == totals["exact"]["history_admissions"] == 128)
        gates = {"finite_precision_competence": competence,
            "projection_benefit": competence and projected["unchanged_correct_lost"] < totals["delta"]["unchanged_correct_lost"]
                and known("projected") > known("delta"),
            "observation_dependence": competence and all(known("projected") > known(a) for a in ("zero", "reset", "mismatch")),
            "oscillator_realization": False, "milestone_complete": False}
        summary = {"status": "failed" if errors else "development_unadjudicated", "counts": counts,
            "errors": errors, "failures": failures, "arms": totals, "geometry_gates": geo, "gates": gates,
            "evaluator_refinement_costs": refinement_costs,
            "evaluator_cost_unit": "Fraction construction/subtraction/abs/comparison calls; not integer primitives or CPU instructions",
            "seconds": time.monotonic() - budget.started, "peak_observed_rss_bytes": budget.peak_observed_rss,
            "costs_scope": "completed operations; partial interrupted consumption separately unknown",
            "known_development_benchmark": True, "independent_validation": False,
            "linear_rule_is_not_SH06": True, "no_model_calls": True, "no_selection": True,
            "fresh_checks_outside_performance_denominator": True, "requires_manifest_and_native_success": True}
        try:
            writer.finish(summary)
        except BaseException as sealing:
            print(json.dumps({"kind": "sealing_failure", "error": repr(sealing)[:4096],
                              "primary_errors": errors, "counts": counts}), file=sys.stderr, flush=True)
            if not errors:
                raise
        finally:
            for sig, handler in previous.items(): signal.signal(sig, handler)
            pc.FREE_BYTES, pc.RSS_BYTES = old_limits


if __name__ == "__main__":
    main()
