"""Development observer: unchanged learner calls, exact conditional means.

No model or old pilot artifacts. Audit state is never passed to the learner.
Run only through the separately registered toy command after source acceptance.
"""
from contextlib import contextmanager
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from unittest.mock import patch

from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import memory as D, schema as S
from experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1 import controller as C
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import bank as B
from experiments.lm_core.substrate_hybrid.sh06 import runtime as R
from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M

ARMS = ("bank", "kv", "no_writes_bank")
ROOMS = ("atrium", "bay", "court", "dock")
EDGES = tuple(sorted((("atrium", "bay"), ("bay", "atrium"),
                      ("bay", "dock"), ("dock", "bay"),
                      ("atrium", "court"), ("court", "atrium"),
                      ("court", "dock"), ("dock", "court"))))
SCHEMA = S.Schema(ROOMS, ("alix", "boris"), ("box", "chart", "seal"), EDGES)
CHECKS = (17, 18, 22)
OUTPUT = Path("experiments/lm_core/substrate_hybrid/rr03_b5_clean_memory_v1/artifacts/diagnostic_v1")
EXPECTED = {"observations": 132, "queries": 108}


def configuration(arm):
    if arm not in ARMS:
        raise ValueError("arm")
    if arm == "kv":
        return S.config("kv", SCHEMA)
    return S.config("bank", SCHEMA, learning=arm == "bank",
                    dimension=128, support=4, history_slots=8)


def events(lineage):
    S.integer(lineage, 0, 1)
    rows = [(S.Key(room, "restricted"), False) for room in ROOMS]
    rows += [(S.Key(a, "open", b), True) for a, b in EDGES]
    rows += [(S.Key("alix", "at"), ("atrium", "dock")[lineage]),
             (S.Key("boris", "at"), ("bay", "court")[lineage]),
             (S.Key("box", "at"), ("atrium", "dock")[lineage]),
             (S.Key("chart", "at"), ("court", "bay")[lineage]),
             (S.Key("seal", "at"), ("bay", "court")[lineage]),
             (S.Key("alix", "at"), ("dock", "atrium")[lineage]),
             (S.Key("bay", "open", "atrium"), False),
             (S.Key("boris", "at"), ("dock", "atrium")[lineage]),
             (S.Key("chart", "at"), ("court", "bay")[lineage]),
             (S.Key("court", "restricted"), True)]
    return [(i, key, value) for i, (key, value) in enumerate(rows, 1)]


def queries():
    return [(S.Key(e, "at"), None) for e in SCHEMA.people + SCHEMA.items] + [
        (S.Key("alix", "at"), 13)]


def rational(x):
    return [x.numerator, x.denominator]


def mean(state, atom):
    active = B.active_cue(C.cue_for(state, atom), len(state.values))
    return sum((Fraction(63 * (65536 - R.cutoff(-sign * state.values[i])),
                         64 * 65536) for i, sign in active), Fraction()) / len(active)


def truth_margin(p, target):
    R.boolean(target)
    return p - Fraction(1, 2) if target else Fraction(62, 128) - p


def displacement(before, after, atom):
    active = B.active_cue(C.cue_for(before, atom), len(before.values))
    return sum((Fraction(63 * abs(R.cutoff(-s * after.values[i]) -
                                 R.cutoff(-s * before.values[i])), 64 * 65536)
                for i, s in active), Fraction()) / len(active)


@contextmanager
def observe_calls(emit):
    """Single-thread observer. Each wrapper calls its original exactly once."""
    real_read, real_observe = C.read, C.observe

    def read(state, atom, tape):
        result = real_read(state, atom, tape)
        p = mean(state, atom)
        emit({"kind": "bit_read", "atom": atom, "known": state.known(atom),
              "mean": rational(p), "positives": result.positives,
              "samples": result.samples, "decision": result.decision,
              "sample_minus_mean": rational(Fraction(result.positives, result.samples) - p)})
        return result

    def observe(state, atom, observed, read_tape, training_tapes, *, learning=True):
        result = real_observe(state, atom, observed, read_tape, training_tapes, learning=learning)
        before, after = mean(state, atom), mean(result.state, atom)
        emit({"kind": "bit_write", "atom": atom, "target": observed,
              "mode": result.mode, "rounds": result.rounds, "prediction": result.prediction,
              "before": list(state.values), "after": list(result.state.values),
              "mean_before": rational(before), "mean_after": rational(after),
              "truth_margin_after": rational(truth_margin(after, observed)),
              "signed_drift": rational(after - before),
              "displacement_bound": rational(displacement(state, result.state, atom)),
              **{f: getattr(result, f) for f in (
                  "proposals", "admitted_proposals", "saturations", "changed_coordinates",
                  "endpoint_samples", "provided_training_bytes", "used_training_bytes")}})
        return result

    with patch.object(C, "read", read), patch.object(C, "observe", observe):
        yield


def known_targets(memory, history):
    """Evaluator-only map, never passed into memory or its wrappers."""
    latest = {SCHEMA.index(key): value for _, key, value in history}
    targets = dict(latest)
    by_tick = {tick: value for tick, _, value in history}
    for slot, (index, tick) in enumerate(memory.slots):
        if index != 65535:
            targets[len(SCHEMA.keys) + slot] = by_tick[tick]
    result = {}
    for address, value in targets.items():
        index = address if address < len(SCHEMA.keys) else memory.slots[address-len(SCHEMA.keys)][0]
        code = SCHEMA.encode(SCHEMA.keys[index], value)
        for bit in range(SCHEMA.bits):
            atom = address * SCHEMA.bits + bit
            if memory.bank.known(atom):
                result[atom] = bool(code >> bit & 1)
    return result


def state_audit(memory, history):
    if memory.bank is None:
        return None
    return [{"atom": atom, "target": target, "mean": rational(mean(memory.bank, atom)),
             "truth_margin": rational(truth_margin(mean(memory.bank, atom), target))}
            for atom, target in sorted(known_targets(memory, history).items())]


def query_diagnosis(memory, key, at, expected, actual, bits):
    if memory.bank is None:
        return {"category": "correct" if actual == expected else "wrong_or_missing"}
    address = memory._address(SCHEMA.index(key), at, D.costs())
    if address is None:
        return {"category": "history_unavailable"}
    code = SCHEMA.encode(key, expected)
    margins = [truth_margin(mean(memory.bank, address * SCHEMA.bits + bit), bool(code >> bit & 1))
               for bit in range(SCHEMA.bits)]
    if not memory.bank.known(address * SCHEMA.bits):
        category = "unknown_address"
    elif actual == expected:
        category = "correct"
    elif any(x <= 0 for x in margins):
        category = "failed_with_nonpositive_truth_margin"
    else:
        category = "failed_despite_positive_truth_margins"
    decisions = [row["decision"] for row in bits]
    sampled_code = (sum(int(x) << i for i, x in enumerate(decisions))
                    if len(decisions) == SCHEMA.bits and all(x is not None for x in decisions) else None)
    return {"category": category, "truth_margins": [rational(x) for x in margins],
            "sampled_code": sampled_code,
            "sample_outcome": "abstention" if sampled_code is None else
                ("invalid_or_unknown_code" if actual is None else "decoded_value")}


class AuditedTapes(D.Tapes):
    """Same generator; generated-byte audits are not consumed-work counters."""
    def __init__(self, emit):
        super().__init__()
        self.emit = emit

    def tape(self, size):
        result = super().tape(size)
        self.emit({"kind": "tape_generated", "tapes": self.audit(),
                   "consumption_attested": False})
        return result


def error_text(error):
    return (type(error).__name__ + ": " + str(error))[:4096]


def native_fallback(row):
    """Best effort only; native process receipt decides completion if I/O dies."""
    try:
        raw = S.canonical(row)
        if len(raw) > 65536:
            raw = S.canonical({"kind": "failure_fallback_too_large", "sealed": False})
        sys.stderr.write(raw.decode("ascii") + "\n")
        sys.stderr.flush()
    except BaseException:
        return False
    return True


@contextmanager
def pending_operation(writer, op_id, memory, before, tapes, cost, failures):
    try:
        writer.emit({"kind": "started", "id": op_id, "checkpoint_hex": before.hex()})
        yield
    except BaseException as primary:
        row = {"kind": "interrupted", "id": op_id, "primary_error": error_text(primary),
               "before_sha256": sha256(before).hexdigest(), "audit_errors": [],
               "observed_partial_cost": dict(cost), "complete_cost_known": False,
               "unmeasured_consumption": None, "generated_bytes_are_not_consumption": True,
               "tapes": None, "checkpoint_hex_available": None}
        for field, get in (("tapes", tapes.audit),
                           ("checkpoint_hex_available", lambda: memory.checkpoint().hex())):
            try:
                row[field] = get()
            except BaseException as error:
                row["audit_errors"].append({"field": field, "error": error_text(error)})
        failures.append(row)
        try:
            writer.emit(row)
        except BaseException as error:
            row["audit_errors"].append({"field": "failure_record", "error": error_text(error)})
            native_fallback(row)
        raise


def finish_safely(writer, summary):
    try:
        writer.finish(summary)
    except BaseException as error:
        summary["finalization_errors"] = [error_text(error)]
        native_fallback({"kind": "terminal_failure", "sealed": False,
            "primary_errors": summary["errors"],
            "finalization_errors": summary["finalization_errors"],
            "counts": summary["counts"], "expected": summary["expected"],
            "failed_operations": summary["failed_operations"]})
        # Do not mask the already propagating primary exception. If execution
        # was otherwise successful, sealing failure must make it fail.
        if not summary["errors"]:
            raise


class Writer:
    def __init__(self, root):
        root.mkdir(parents=True, exist_ok=False)
        self.root, self.size = root, 0
        self.stream = (root / "rows.jsonl").open("xb")

    def emit(self, row):
        raw = S.canonical(row) + b"\n"
        if self.size + len(raw) > 60 * 1024**2:
            raise RuntimeError("artifact ceiling")
        self.stream.write(raw)
        self.stream.flush()
        self.size += len(raw)

    def finish(self, summary):
        self.stream.close()
        raw = S.canonical(summary) + b"\n"
        if len(raw) > 1024**2:
            raise RuntimeError("summary ceiling")
        with (self.root / "summary.json").open("xb") as f:
            f.write(raw)
        inventory = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes()).hexdigest()}
                     for p in sorted(self.root.iterdir()) if p.is_file()}
        with (self.root / "manifest.json").open("xb") as f:
            f.write(S.canonical(inventory) + b"\n")


def main():
    branch = subprocess.check_output(["git", "branch", "--show-current"], text=True).strip()
    if not branch.startswith("codex/run-") or subprocess.check_output(["git", "status", "--porcelain"]):
        raise RuntimeError("requires clean registered run worktree")
    if shutil.disk_usage(".").free < 20 * 1024**3:
        raise RuntimeError("disk floor")
    writer = Writer(OUTPUT)
    start = time.monotonic()
    counts = {"observations": 0, "queries": 0}
    totals = {a: {"correct": 0, "queries": 0, "costs": D.costs(), "max_checkpoint_bytes": 0,
                  "diagnoses": {}} for a in ARMS}
    errors, failed_operations = [], []
    try:
        initial = D.Memory(configuration("bank")).bank
        cues = [dict(B.active_cue(C.cue_for(initial, atom), 128)) for atom in range(initial.atoms)]
        writer.emit({"kind": "cue_geometry", "cues": cues,
            "overlap_pairs": [[a, b, len(set(cues[a]) & set(cues[b])),
                sum(cues[a][i] * cues[b][i] for i in set(cues[a]) & set(cues[b]))]
                for a in range(len(cues)) for b in range(a + 1, len(cues))]})
        for lineage in (0, 1):
            for arm in ARMS:
                memory = D.Memory(configuration(arm))
                history = []
                for tick, key, value in events(lineage):
                    operations = [("observe", key, None, value)]
                    if tick in CHECKS:
                        operations += [("query", k, at, None) for k, at in queries()]
                    for kind, op_key, at, value in operations:
                        if time.monotonic() - start > 840 or shutil.disk_usage(".").free < 20 * 1024**3:
                            raise RuntimeError("wall/disk stop")
                        op_id = f"{lineage}:{arm}:{tick}:{kind}:{op_key.subject}:{at}"
                        before = memory.checkpoint()
                        memory = D.Memory.restore(before)
                        if memory.checkpoint() != before:
                            raise RuntimeError("restore drift")
                        cost, trace = D.costs(), []
                        def emit(row):
                            writer.emit({"id": op_id, **row})
                            if row["kind"] == "bit_read":
                                trace.append(row)
                        tapes = AuditedTapes(emit)
                        started = time.monotonic()
                        with pending_operation(writer, op_id, memory, before, tapes, cost, failed_operations):
                            with observe_calls(emit):
                                if kind == "observe":
                                    memory.observe(op_key, value, tick, tapes=tapes, audit=cost)
                                    actual = None
                                else:
                                    actual = memory.read(op_key, at, tapes=tapes, audit=cost)
                            seconds = time.monotonic() - started
                            if kind == "observe":
                                history.append((tick, op_key, value))
                                detail = {"truth": value, "state_margins": state_audit(memory, history)}
                            else:
                                expected = [v for t, k, v in history if k == op_key and (at is None or t <= at)][-1]
                                detail = {"expected": expected, "actual": actual,
                                          **query_diagnosis(memory, op_key, at, expected, actual, trace)}
                            after = memory.checkpoint()
                            writer.emit({"kind": "complete", "id": op_id, "operation": kind,
                                "key": op_key.wire(), "at": at, "detail": detail, "cost": cost,
                                "tapes": tapes.audit(), "compute_plus_trace_seconds": seconds,
                                "before_sha256": sha256(before).hexdigest(),
                                "after_sha256": sha256(after).hexdigest(), "checkpoint_hex": after.hex()})
                        # Completed counts/costs advance only after a complete
                        # record was successfully emitted; interrupted counters
                        # remain separately available, never silently zeroed.
                        if kind == "observe":
                            counts["observations"] += 1
                        else:
                            counts["queries"] += 1
                            totals[arm]["queries"] += 1
                            totals[arm]["correct"] += int(actual == expected)
                            cats = totals[arm]["diagnoses"]
                            cats[detail["category"]] = cats.get(detail["category"], 0) + 1
                        totals[arm]["max_checkpoint_bytes"] = max(totals[arm]["max_checkpoint_bytes"], len(before), len(after))
                        for field, number in cost.items():
                            totals[arm]["costs"][field] += number
                    print(json.dumps({"lineage": lineage, "arm": arm, "tick": tick}), flush=True)
        if counts != EXPECTED:
            raise RuntimeError("fixed census mismatch")
    except BaseException as error:
        errors.append(error_text(error))
        raise
    finally:
        finish_safely(writer, {"status": "failed" if errors else "development_unadjudicated",
            "expected": EXPECTED, "counts": counts, "errors": errors,
            "failed_operations": failed_operations, "finalization_errors": [],
            "cost_totals_scope": "completed_operations_only",
            "unmeasured_interrupted_consumption": None, "requires_manifest_and_native_success": True,
            "arms": totals, "seconds": time.monotonic() - start,
            "model_calls": 0, "same_process_checkpoint_roundtrips": True,
            "conditional_mean_not_runtime_law": True})


if __name__ == "__main__":
    main()
