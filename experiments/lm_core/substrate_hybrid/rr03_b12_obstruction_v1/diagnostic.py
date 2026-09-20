"""Frozen B11 state diagnosis, not a learner or a new trajectory run."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
import time
import unittest
from unittest.mock import patch
from ..rr03_b11_aligned_trajectories_v1 import experiment as B

D, L, M, A, E = B.D, B.L, B.M, B.A, B.E
HERE = Path(__file__).parent
INPUT = HERE.parent / "rr03_b11_aligned_trajectories_v1/artifacts/trajectories_v1"
OUT = HERE / "artifacts/obstruction_v1"
INPUT_PINS = {
    "rows.jsonl": "8e8f00b3bde64644dce6416cf27b3766ae11981ebd99dda701a8b9bf5c554a0c",
    "summary.json": "3e08e4de929e559a281e5bf8968f86bb2180d0f73b9bb18c79fc084b7715dc57"}
MODES = ("original_outer", "original_inner", "acquisition_outer", "current_outer")
QUANTUM = F(1, 16777216)


def canonical(value):
    return B.canonical(value)


def system(state, targets, current_limit, mode, limits):
    L.require(mode in MODES and len(targets) == 6, "system domain")
    L.require(len(state.values) == 128 and state.support == 4, "fixed geometry")
    selected = sorted(a for a in targets if mode != "current_outer" or a < current_limit)
    L.require(len(selected) == (3 if mode == "current_outer" else 6), "target census")
    protected = ([a for a in range(state.atoms) if state.known(a) and a not in targets]
                 if mode.startswith("original") else [])
    rows, rhs, names, classes = [], [], [], []
    inner = mode == "original_inner"
    for atom in selected + protected:
        row = [F(v, 4) for v in A.partitioned_cue(state, atom)]
        if atom in targets:
            reserve = F(1, 32) + (QUANTUM if inner else 0)
            low, high = ((F(1, 2) + reserve, None) if targets[atom]
                         else (None, F(31, 64) - reserve))
            category = "current_target" if atom < current_limit else "history_target"
        else:
            low, high = D.own_interval(D.P.mean(state.values, A.partitioned_cue(state, atom)))
            category = "current_protection" if atom < current_limit else "history_protection"
        lo_error = limits["e_min" if inner else "e_max"]
        hi_error = limits["e_max" if inner else "e_min"]
        if low is not None:
            rows.append([-v for v in row]); rhs.append(-((low - D.BASE) / D.SCALE - lo_error))
            names.append(f"atom:{atom}:lower"); classes.append(category)
        if high is not None:
            rows.append(row); rhs.append((high - D.BASE) / D.SCALE - hi_error)
            names.append(f"atom:{atom}:upper"); classes.append(category)
    used = [j for j in range(128) if any(row[j] for row in rows)]
    matrix = [[row[j] for j in used] for row in rows]
    shifted = [b - limits["z_min"] * sum(row) for row, b in zip(matrix, rhs, strict=True)]
    for j, coord in enumerate(used):
        matrix.append([F(int(k == j)) for k in range(len(used))])
        shifted.append(limits["z_max"] - limits["z_min"])
        names.append(f"coordinate:{coord}:upper"); classes.append("upper_box")
    return {"matrix": matrix, "rhs": shifted, "coordinates": used,
            "row_names": names, "row_classes": classes}


def inspect(state, targets, current_limit, mode, limits, table, result):
    spec = system(state, targets, current_limit, mode, limits)
    a, b, used = spec["matrix"], spec["rhs"], spec["coordinates"]
    detail = {"constraints": spec, "constraint_sha256": sha256(canonical(spec)).hexdigest()}
    if result["status"] == "feasible":
        x = result["primal"]
        L.require(L.check_primal(a, b, x), "invalid primal")
        new = list(state.values)
        for j, k in zip(used, D.quantize([v + limits["z_min"] for v in x], table), strict=True):
            new[j] = k
        detail["candidate"] = new
        detail["original_metrics"] = M.verify(state, tuple(new), targets)
        shifted = [table[new[j] + 32768] - limits["z_min"] for j in used]
        detail["quantized_auxiliary_feasible"] = L.check_primal(a, b, shifted)
    elif result["status"] == "infeasible":
        weights = result["dual"]
        L.require(L.check_dual(a, b, weights), "invalid dual")
        detail["dual_dot_rhs"] = sum(v * w for v, w in zip(weights, b, strict=True))
        detail["lower_box_weights"] = [sum(weights[i] * a[i][j] for i in range(len(b)))
                                       for j in range(len(used))]
        detail["dual_support"] = [
            {"row": name, "class": category, "weight": w}
            for name, category, w in zip(spec["row_names"], spec["row_classes"], weights, strict=True) if w]
    else:
        L.require(result["status"] == "unresolved", "unknown solver status")
    return detail


def conclusion(witness, contradictions):
    L.require(not (witness and contradictions), "witness/obstruction contradiction")
    return "FEASIBLE_WITNESS" if witness else "INFEASIBLE_CERTIFICATE" if contradictions else "UNRESOLVED"


def transition(before, after, expected):
    return ("correct" if B.score(before, expected) else "incorrect") + "_to_" + (
        "correct" if B.score(after, expected) else "incorrect")


def current_census(old, new, truth, target):
    latest = {k: v for _, k, v in truth}
    facts = []
    for key, expected in latest.items():
        before, _ = old.read(key); after, _ = new.read(key)
        facts.append({"key": key.wire(), "target": key == target, "expected": expected,
                      "before": before, "after": after, "transition": transition(before, after, expected)})
    return facts


def query_provenance(memory, truth, admissions, key, at):
    tick, _, expected = [r for r in truth if r[1] == key and (at is None or r[0] <= at)][-1]
    admitted = admissions[tick]
    in_slot = ((memory.inner.schema.index(key), tick) in memory.inner.slots) if at is not None else None
    return {"source_tick": tick, "source_admitted": admitted, "source_in_history_slot": in_slot,
            "admitted_source_evicted": at is not None and admitted and not in_slot,
            "expected": expected}


def saved_audit(writer):
    for name, digest in INPUT_PINS.items():
        L.require(sha256((INPUT / name).read_bytes()).hexdigest() == digest, "B11 input drift")
    records = {}
    for line in (INPUT / "rows.jsonl").read_text().splitlines():
        row = json.loads(line); records.setdefault(row["stream"], []).append(row)
    expected_names = {f"{arm}:{h}:{case}" for h in (8, 24) for arm in ("aligned", "nominal") for case in (0, 1)}
    expected_names |= {f"kv:0:{case}" for case in (0, 1)}
    L.require(set(records) == expected_names, "B11 stream census")
    expected_summary = json.loads((INPUT / "summary.json").read_text())["fresh_trajectories"]
    totals, selections, audit = {}, [], {"operations": 0, "bank_observations": 0, "bank_queries": 0}
    for name in sorted(records):
        arm, hs, cs = name.split(":"); h, case = int(hs), int(cs)
        truth, admissions, first = [], {}, None
        cell, transitions = B.counts(), {}
        last = B.Memory(arm, h).checkpoint(); operations = list(E.operations(case))
        L.require(len(records[name]) == len(operations) == 52, "52 operations per stream")
        for row, op in zip(records[name], operations, strict=True):
            writer.bounds()
            tick, kind, key, at, value, cohort = op
            L.require((row["tick"], row["operation"], row["key"], row["at"], row["cohort"],
                       row["operator"], row["horizon"], row["case"]) ==
                      (tick, kind, key.wire(), at, cohort, arm, h, case), "saved operation identity")
            before, after = bytes.fromhex(row["before_hex"]), bytes.fromhex(row["after_hex"])
            L.require(before == last, "saved checkpoint chain")
            old, new = B.Memory.restore(before), B.Memory.restore(after)
            L.require(old.operator == new.operator == arm and old.inner.config == new.inner.config,
                      "operator/configuration mutation")
            detail = row["detail"]
            if kind == "observe":
                L.require(B.score(detail["observation"], value), "saved observation")
                truth.append((tick, key, value)); admissions[tick] = detail["admitted"]
                L.require(type(detail["admitted"]) is bool, "admission type")
                if not detail["admitted"]:
                    L.require(before == after, "rejection rollback")
                    if first is None: first = row
                if arm != "kv":
                    targets = M.target_atoms(old.inner, key, value)
                    L.require(detail["targets"] == {str(k): v for k, v in targets.items()}, "saved targets")
                    proposal = detail["proposal"]
                    metrics = None if proposal is None else M.verify(old.inner.bank, tuple(proposal), targets)
                    L.require(metrics == detail["metrics"], "saved original gate")
                    L.require(detail["admitted"] == (metrics is not None and metrics["joint"]), "saved admission")
                    if detail["admitted"]:
                        expected = M.commit_bank(old.inner, tuple(proposal), targets, key, tick)
                        L.require(new.inner.checkpoint() == expected.checkpoint(), "saved full commit")
                    facts = current_census(old, new, truth, key)
                    for fact in facts:
                        label = ("target:" if fact["target"] else "unchanged:") + fact["transition"]
                        transitions[label] = transitions.get(label, 0) + 1
                    writer.emit({"kind": "competence", "stream": name, "tick": tick,
                                 "admitted": detail["admitted"], "revision": any(k == key for _, k, _ in truth[:-1]),
                                 "facts": facts})
                    audit["bank_observations"] += 1
            else:
                L.require(before == after, "query purity")
                actual, readout = old.read(key, at); expected = B.expected_answer(truth, key, at)
                L.require(B.score(actual, detail["actual"]) and B.score(expected, detail["expected"]) and
                          B.score(actual, expected) == detail["correct"], "saved query scoring")
                L.require(all(detail[k] == v for k, v in readout.items()), "saved exact readout")
                if arm != "kv":
                    provenance = query_provenance(old, truth, admissions, key, at)
                    writer.emit({"kind": "query_provenance", "stream": name, "tick": tick,
                                 "key": key.wire(), "at": at, "cohort": cohort, "actual": actual,
                                 "correct": detail["correct"], **provenance})
                    audit["bank_queries"] += 1
            B.tally(cell, kind, detail, cohort, before, after); last = after; audit["operations"] += 1
        L.require(all(value == expected_summary[name][key] for key, value in cell.items()), "saved cohort totals")
        totals[name] = {**cell, "current_fact_transitions": transitions}
        if arm == "aligned":
            L.require(first is not None and first["tick"] == 6, "first aligned rejection selector")
            selections.append(first)
    L.require(audit == {"operations": 520, "bank_observations": 192, "bank_queries": 224}, "audit census")
    L.require(len(selections) == 4, "four selected states")
    selections.sort(key=lambda row: (row["horizon"], row["case"]))
    return selections, totals, audit


class Writer:
    def __init__(self, start):
        self.start, self.bytes = start, 0
        self.stream = (OUT / "rows.jsonl").open("x")

    def bounds(self):
        L.require(time.monotonic() - self.start < 780, "780s soft stop")
        L.require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB disk stop")

    def emit(self, row):
        raw = canonical(row) + b"\n"; self.bytes += len(raw)
        L.require(self.bytes < 31 * 1024**2, "32 MiB artifacts cap")
        self.stream.write(raw.decode()); self.stream.flush()


def run():
    started = time.monotonic()
    L.require(not OUT.exists(), "output exists; no retry")
    L.require(shutil.disk_usage(HERE).free >= 5 * 1024**3, "5 GiB preflight")
    OUT.mkdir(parents=True); writer = Writer(started)
    summary = {"complete": False, "errors": [], "systems": [], "conclusions": {},
               "new_sampled_endpoints": 0, "model_calls": 0, "python": sys.version}
    try:
        suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(name) for name in
                                   (D.__package__ + ".test_source", __package__ + ".test_source"))
        tests = unittest.TextTestRunner(verbosity=2).run(suite)
        summary["tests"] = {"run": tests.testsRun, "failures": len(tests.failures), "errors": len(tests.errors)}
        L.require(tests.wasSuccessful() and tests.testsRun == 32, "planted fixtures")
        table, limits = D.domain(); summary["domain"] = limits
        selections, totals, census = saved_audit(writer)
        summary["saved_b11_totals"], summary["saved_census"] = totals, census
        states, systems = set(), {mode: set() for mode in MODES}
        for saved in selections:
            old = B.Memory.restore(bytes.fromhex(saved["before_hex"]))
            state, targets = old.inner.bank, {int(k): v for k, v in saved["detail"]["targets"].items()}
            limit = len(old.inner.schema.keys) * 3
            states.add(sha256(canonical({"values": state.values, "seen": list(state.seen),
                                         "atoms": state.atoms, "targets": targets})).hexdigest())
            witness, contradictions = False, []
            for mode in MODES:
                writer.bounds(); began = time.monotonic()
                spec = system(state, targets, limit, mode, limits)
                result = L.solve(spec["matrix"], spec["rhs"], writer.bounds)
                detail = inspect(state, targets, limit, mode, limits, table, result)
                joint = detail.get("original_metrics", {}).get("joint", False)
                witness |= joint
                if mode.endswith("outer") and result["status"] == "infeasible": contradictions.append(mode)
                systems[mode].add(detail["constraint_sha256"])
                writer.emit({"kind": "system", "stream": saved["stream"], "tick": saved["tick"],
                             "mode": mode, "before_hex": saved["before_hex"], "targets": targets,
                             "current_limit": limit, "result": result, "check": detail,
                             "seconds": time.monotonic() - began})
                cell = {"stream": saved["stream"], "mode": mode, "status": result["status"],
                        "pivots": result["pivots"], "original_integer_witness": joint,
                        "constraint_sha256": detail["constraint_sha256"]}
                summary["systems"].append(cell); print(json.dumps(cell, sort_keys=True), flush=True)
            summary["conclusions"][saved["stream"]] = {
                "verdict": conclusion(witness, contradictions), "necessary_contradictions": contradictions}
        summary["unique_selected_bank_states"] = len(states)
        summary["unique_systems"] = {mode: len(hashes) for mode, hashes in systems.items()}
        L.require(len(summary["systems"]) == 16, "sixteen systems")
        summary["complete"] = True
    except BaseException as error:
        summary["errors"].append(type(error).__name__ + ": " + str(error)); raise
    finally:
        writer.stream.close(); summary["seconds"] = time.monotonic() - started
        (OUT / "summary.json").write_bytes(canonical(summary) + b"\n")
        files = {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(OUT.iterdir()) if p.is_file()}
        (OUT / "manifest.json").write_text(json.dumps(files, sort_keys=True, indent=2) + "\n")


def main():
    with patch.object(A.R, "endpoint_at", side_effect=AssertionError("no sampled endpoints")), \
         patch.object(A.R, "guarded_train", side_effect=AssertionError("no primitive training")), \
         patch.object(A.D.secrets, "token_bytes", side_effect=AssertionError("no random nonce")):
        run()
