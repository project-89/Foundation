"""Registered B7 driver. Evaluator values/margins never enter admission.py."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import time

from . import admission as P

G, D, C, S, B = P.G, P.D, P.C, P.S, P.B
OUTPUT = Path("experiments/lm_core/substrate_hybrid/rr03_b7_protected_write_v1/artifacts/admission_v1")
EXPECTED = {"observations": 288, "queries": 336}
CHECKS = (17, 18, 22, 24)


def events(lineage):
    S.integer(lineage, 0, 1)
    rows = [(S.Key(room, "restricted"), False) for room in G.ROOMS]
    rows += [(S.Key(a, "open", b), True) for a, b in G.EDGES]
    names = G.SCHEMA.people + G.SCHEMA.items
    values = (("bay", "court", "dock", "atrium", "bay"),
              ("court", "bay", "atrium", "dock", "court"))[lineage]
    rows += [(S.Key(name, "at"), value) for name, value in zip(names, values, strict=True)]
    rows += [(S.Key("alix", "at"), ("court", "bay")[lineage]),
             (S.Key("bay", "open", "atrium"), False),
             (S.Key("boris", "at"), ("bay", "court")[lineage]),
             (S.Key("chart", "at"), values[3]),
             (S.Key("court", "restricted"), True),
             (S.Key("seal", "at"), ("atrium", "dock")[lineage]),
             (S.Key("chart", "at"), ("dock", "atrium")[lineage])]
    return [(i, key, value) for i, (key, value) in enumerate(rows, 1)]


def operations(lineage):
    for tick, key, value in events(lineage):
        yield tick, "observe", key, None, value, "observation"
        if 13 <= tick <= 16:
            yield tick, "query", key, None, None, "immediate"
        if tick in CHECKS:
            for q, at in G.queries():
                cohort = "historical" if at is not None else "protected" if q.subject == "box" else "current"
                yield tick, "query", q, at, None, cohort


def identity(lineage, arm, tick, kind, key, at):
    return f"{lineage}:{arm}:{tick}:{kind}:{key.subject}:{key.relation}:{key.object}:{at}"


def geometry():
    result = {}
    for arm in ("base8", "base24"):
        state = P.Memory(arm).bank
        cues = [dict(B.active_cue(P.partitioned_cue(state, atom), 128)) for atom in range(state.atoms)]
        result[arm] = {"cues": cues, "overlap_pairs": [
            [a, b, len(set(cues[a]) & set(cues[b])),
             sum(cues[a][i] * cues[b][i] for i in set(cues[a]) & set(cues[b]))]
            for a in range(len(cues)) for b in range(a + 1, len(cues))]}
    return result


def execute(writer):
    start = time.monotonic()
    counts = {"observations": 0, "queries": 0}
    totals = {a: {"correct": 0, "queries": 0, "costs": P.costs(), "max_checkpoint_bytes": 0,
                  "diagnoses": {}, "cohorts": {}, "lineages": {}} for a in P.ARMS}
    errors, failed_operations = [], []
    try:
        writer.emit({"kind": "cue_geometry", **geometry()})
        for lineage in (0, 1):
            for arm in P.ARMS:
                memory, history = P.Memory(arm), []
                for tick, kind, key, at, value, cohort in operations(lineage):
                    if time.monotonic() - start > 5280 or shutil.disk_usage(".").free < 20 * 1024**3:
                        raise RuntimeError("wall/disk stop")
                    op_id = identity(lineage, arm, tick, kind, key, at)
                    before = memory.checkpoint()
                    memory = P.Memory.restore(before)
                    if memory.checkpoint() != before:
                        raise RuntimeError("restore drift")
                    cost, trace = P.costs(), []

                    def emit(row):
                        writer.emit({"id": op_id, **row})
                        if row["kind"] == "bit_read":
                            trace.append(row)

                    tapes = G.AuditedTapes(emit)
                    started = time.monotonic()
                    with G.pending_operation(writer, op_id, memory, before, tapes, cost, failed_operations):
                        with memory.scope(tapes, emit) as inner:
                            if kind == "observe":
                                inner.observe(key, value, tick, tapes=tapes, audit=cost)
                                seconds = time.monotonic() - started
                                history.append((tick, key, value))
                                detail = {"truth": value, "admitted": memory.last_admitted, "state_margins": G.state_audit(inner, history)}
                            else:
                                actual = inner.read(key, at, tapes=tapes, audit=cost)
                                seconds = time.monotonic() - started
                                expected = [v for t, k, v in history if k == key and (at is None or t <= at)][-1]
                                detail = {"expected": expected, "actual": actual,
                                    **G.query_diagnosis(inner, key, at, expected, actual, trace)}
                        after = memory.checkpoint()
                        writer.emit({"kind": "complete", "id": op_id, "operation": kind,
                            "key": key.wire(), "at": at, "cohort": cohort, "detail": detail,
                            "cost": cost, "tapes": tapes.audit(), "compute_plus_trace_seconds": seconds,
                            "before_sha256": sha256(before).hexdigest(), "after_sha256": sha256(after).hexdigest(),
                            "checkpoint_hex": after.hex()})
                    if kind == "observe":
                        counts["observations"] += 1
                    else:
                        counts["queries"] += 1
                        total = totals[arm]
                        correct = int(actual == expected)
                        total["queries"] += 1
                        total["correct"] += correct
                        category = detail["category"]
                        total["diagnoses"][category] = total["diagnoses"].get(category, 0) + 1
                        for container, name in ((total["cohorts"], cohort), (total["lineages"], str(lineage))):
                            record = container.setdefault(name, {"correct": 0, "queries": 0})
                            record["queries"] += 1
                            record["correct"] += correct
                    totals[arm]["max_checkpoint_bytes"] = max(totals[arm]["max_checkpoint_bytes"], len(before), len(after))
                    for field, number in cost.items():
                        totals[arm]["costs"][field] += number
                    print(json.dumps({"id": op_id, "completed": sum(counts.values())}), flush=True)
        if counts != EXPECTED:
            raise RuntimeError("fixed census mismatch")
    except BaseException as error:
        errors.append(G.error_text(error))
        raise
    finally:
        G.finish_safely(writer, {"status": "failed" if errors else "development_unadjudicated",
            "expected": EXPECTED, "counts": counts, "errors": errors, "failed_operations": failed_operations,
            "finalization_errors": [], "cost_totals_scope": "completed_operations_only",
            "unmeasured_interrupted_consumption": None, "requires_manifest_and_native_success": True,
            "arms": totals, "seconds": time.monotonic() - start, "model_calls": 0,
            "same_process_checkpoint_roundtrips": True, "conditional_mean_not_runtime_law": True})


def main():
    branch = subprocess.check_output(["git", "branch", "--show-current"], text=True).strip()
    if not branch.startswith("codex/run-") or subprocess.check_output(["git", "status", "--porcelain"]):
        raise RuntimeError("requires clean registered run worktree")
    if shutil.disk_usage(".").free < 20 * 1024**3:
        raise RuntimeError("disk floor")
    execute(G.Writer(OUTPUT))


if __name__ == "__main__":
    main()
